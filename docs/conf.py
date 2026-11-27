import os
import sys

sys.path.insert(0, os.path.abspath("../src"))

from krogoco_calendar import __version__  # noqa: E402

project = "krogoco-calendar"
copyright = "2026, Jonny Bergdahl"
author = "Jonny Bergdahl"
release = __version__
version = __version__

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.intersphinx",
    "sphinx.ext.viewcode",
]

autodoc_member_order = "bysource"
autodoc_typehints = "description"

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "icalendar": ("https://icalendar.readthedocs.io/en/stable/", None),
    "requests": ("https://requests.readthedocs.io/en/latest/", None),
}

exclude_patterns = ["_build"]

html_theme = "sphinx_rtd_theme"
