"""Crawl a local directory tree representing a site, parsing each file."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import List

from cacheflow.config import CacheflowConfig
from cacheflow.hashing import hash_file
from cacheflow.logger import get_logger
from cacheflow.parser import ParsedFile, parse_file
from cacheflow.utils import iter_files, relative_path

logger = get_logger(__name__)


@dataclass
class CrawlResult:
    root: str
    entries: List["CrawlEntry"] = field(default_factory=list)

    def to_manifest_dict(self) -> dict:
        return {entry.rel_path: entry.digest for entry in self.entries}


@dataclass
class CrawlEntry:
    rel_path: str
    abs_path: str
    digest: str
    size: int
    parsed: ParsedFile


def crawl(config: CacheflowConfig) -> CrawlResult:
    """Walk the configured root, hash and parse each matching file."""
    root = Path(config.root)
    if not root.exists():
        raise FileNotFoundError(f"Crawl root does not exist: {root}")

    files = iter_files(root, include_ext=config.include_ext, exclude_dirs=config.exclude_dirs)
    logger.info("Found %d candidate file(s) under %s", len(files), root)

    entries: List[CrawlEntry] = []
    for file_path in files:
        digest = hash_file(file_path, algo=config.hash_algo)
        parsed = parse_file(file_path)
        entries.append(
            CrawlEntry(
                rel_path=relative_path(file_path, root),
                abs_path=str(file_path.resolve()),
                digest=digest,
                size=file_path.stat().st_size,
                parsed=parsed,
            )
        )

    logger.info("Crawled %d file(s)", len(entries))
    return CrawlResult(root=str(root.resolve()), entries=entries)
