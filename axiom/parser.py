"""Lightweight parsers for extracting referenced assets from site files.

No external dependencies are used so the package stays install-light;
regex-based extraction is sufficient for manifest/crawl purposes.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import List

_HTML_ATTR_RE = re.compile(
    r"""(?:href|src)\s*=\s*["']([^"'#][^"']*)["']""", re.IGNORECASE
)
_CSS_URL_RE = re.compile(r"""url\(\s*["']?([^"')]+)["']?\s*\)""", re.IGNORECASE)


@dataclass
class ParsedFile:
    path: str
    kind: str  # "html", "css", "js", "text"
    links: List[str] = field(default_factory=list)
    title: str | None = None


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except (UnicodeDecodeError, OSError):
        return ""


def parse_html(path: str | Path) -> ParsedFile:
    """Extract href/src links and the <title> from an HTML file."""
    file_path = Path(path)
    content = _read_text(file_path)
    links = sorted(set(_HTML_ATTR_RE.findall(content)))

    title_match = re.search(r"<title[^>]*>(.*?)</title>", content, re.IGNORECASE | re.DOTALL)
    title = title_match.group(1).strip() if title_match else None

    return ParsedFile(path=str(file_path), kind="html", links=links, title=title)


def parse_css(path: str | Path) -> ParsedFile:
    """Extract url(...) references from a CSS file."""
    file_path = Path(path)
    content = _read_text(file_path)
    links = sorted(set(_CSS_URL_RE.findall(content)))
    return ParsedFile(path=str(file_path), kind="css", links=links)


def parse_file(path: str | Path) -> ParsedFile:
    """Dispatch to the right parser based on file extension."""
    file_path = Path(path)
    suffix = file_path.suffix.lower()

    if suffix in (".html", ".htm"):
        return parse_html(file_path)
    if suffix == ".css":
        return parse_css(file_path)

    # Fallback: treat as plain text with no extracted links.
    kind = "js" if suffix == ".js" else "text"
    return ParsedFile(path=str(file_path), kind=kind, links=[])
