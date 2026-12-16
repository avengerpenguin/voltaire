import os
import re
import tempfile
from subprocess import DEVNULL, PIPE, run

from markdown.extensions import Extension
from markdown.preprocessors import Preprocessor

MERMAID_START = re.compile(r"^```[\ \t]*[Mm]ermaid[\ \t]*$")
MERMAID_END = re.compile(r"^```[\ \t]*$")
CONF_FILE = os.path.join(os.path.dirname(os.path.realpath(__file__)), "mermaid.json")


def generate_image(mermaid_code: str) -> str:
    """
    Converts Mermaid source code to SVG.
    :param mermaid_code: Mermaid input code as a string.
    :return: SVG code as a string.
    """
    with tempfile.NamedTemporaryFile(delete=False) as source:
        source.write(mermaid_code.encode("utf-8"))
        source_name = source.name

    name = f"{source_name}.svg"
    cmdline = [
        "npm",
        "exec",
        "--package=@mermaid-js/mermaid-cli",
        "--",
        "mmdc",
        "-i",
        source_name,
        "-o",
        name,
        "-c",
        CONF_FILE,
    ]

    try:
        result = run(cmdline, stdout=DEVNULL, stderr=PIPE, check=False)
    except OSError as exc:
        raise RuntimeError(f"Failed to run mermaid: {exc}") from exc

    if result.returncode != 0:
        raise RuntimeError(
            f"Error calling mermaid: {result.stderr!s}\n"
            f"Temp files: {source_name} and {name}\n"
            f"Command: {' '.join(cmdline)}"
        )

    os.remove(source_name)
    with open(name, encoding="utf-8") as svg_file:
        svg_string = svg_file.read()
    os.remove(name)
    return svg_string


class MermaidProcessor(Preprocessor):
    def run(self, lines: list[str]) -> list[str]:
        def gen():
            looking_for_mermaids = True
            mermaid_code = ""

            for line in lines:
                # Ad hoc state machine to the rescue! (We only have two states:
                # either we're waiting for a potential Mermaid block or we're in
                # the middle of processing one).
                if looking_for_mermaids:
                    if MERMAID_START.match(line):
                        # Caught a Mermaid! Switch state so the other other state
                        # can start slurping the Mermaid code.
                        looking_for_mermaids = False
                        continue
                    else:
                        # No mermaids sighted yet. Leave alone what's not ours
                        # to touch.
                        yield line
                else:
                    if MERMAID_END.match(line):
                        # Finished gobbling code. Convert to SVG, yield the SVG code
                        # instead of the Mermaid source we've been gobbling.
                        yield generate_image(mermaid_code)
                        # Reset the Mermaid code buffer and start looking for
                        # more mermaids in the same document...
                        mermaid_code = ""
                        looking_for_mermaids = True
                        continue
                    else:
                        # Slurp up that Mermaid code and gobble[1] the lines so they
                        # get removed from the source Markdown.
                        # [1] i.e. don't yield the lines
                        mermaid_code += line + "\n"
                        continue

        return list(gen())


class MermaidExtension(Extension):
    def extendMarkdown(self, md):
        md.preprocessors.register(MermaidProcessor(), "mermaid", 35)
        md.registerExtension(self)


def makeExtension(**kwargs):  # pragma: no cover
    return MermaidExtension(**kwargs)
