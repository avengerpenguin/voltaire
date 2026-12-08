import os
from pathlib import Path
from typing import Dict, List, Optional

PATH = "content"
PAGE_PATHS = ["."]
ARTICLE_PATHS = ["posts"]
# Site-level static files are conventionally kept alongside content, not inside
# it. Map the optional CSS override back into the generated site's static tree.
STATIC_PATHS: List[str] = ["../static"]
EXTRA_PATH_METADATA = {
    "../static/css/style.css": {"path": "static/css/style.css"},
}

SLUGIFY_SOURCE = "basename"

PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"
ARTICLE_URL = "{slug}/"
ARTICLE_SAVE_AS = "{slug}/index.html"

TIMEZONE = "Europe/London"

# Shared metadata defaults. Sites can set these to provide a concise fallback
# description and a default social-sharing image. OPEN_GRAPH_IMAGE may be an
# absolute URL, a root-relative path, or a path relative to SITEURL.
SITE_DESCRIPTION: Optional[str] = None
OPEN_GRAPH_IMAGE: Optional[str] = None

# Google Analytics 4. GOOGLE_TAG_ID remains supported as a legacy alias.
GA4_MEASUREMENT_ID: Optional[str] = None
AFFILIATE_RULES: List[Dict[str, str]] = []
# Enable when a certified IAB TCF CMP supplies consent choices. This sets
# denied regional defaults before Google tags load and enables Google's TCF
# integration; it does not itself provide a consent banner or CMP.
GOOGLE_TCF_CONSENT_MODE = False

FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
TRANSLATION_FEED_ATOM = None

PLUGINS = [
    "pelican.plugins.sitemap",
    "voltaire.stats",
    "voltaire.wikilinks",
]
SITEMAP = {
    "format": "xml",
    "exclude": ["search/"],
}

THEME = os.path.join(os.path.dirname(os.path.realpath(__file__)), "theme")
THEME_STATIC_PATHS = [os.path.join(THEME, "static")]

# LOCAL_CSS: Optional[str] = os.path.join(os.getcwd(), "static", "css", "style.css")
LOCAL_CSS: Optional[str] = None
path: Path = Path.cwd() / "static" / "css" / "style.css"
if path.exists():
    LOCAL_CSS = str(path)

MARKDOWN = {
    "extension_configs": {
        "voltaire.mermaid": {},
        "plantuml_markdown": {},
        "markdown.extensions.extra": {},
        "markdown.extensions.toc": {},
    },
    "output_format": "html5",
}

TYPOGRIFY = True
