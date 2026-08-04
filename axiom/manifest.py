"""Build, persist, and diff manifests of file hashes for cache invalidation."""
from __future__ import annotations

import json
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List

from cacheflow.crawler import CrawlResult

MANIFEST_VERSION = 1


@dataclass
class ManifestDiff:
    added: List[str] = field(default_factory=list)
    removed: List[str] = field(default_factory=list)
    changed: List[str] = field(default_factory=list)
    unchanged: List[str] = field(default_factory=list)

    @property
    def has_changes(self) -> bool:
        return bool(self.added or self.removed or self.changed)

    def summary(self) -> str:
        return (
            f"+{len(self.added)} added, "
            f"-{len(self.removed)} removed, "
            f"~{len(self.changed)} changed, "
            f"={len(self.unchanged)} unchanged"
        )


def build_manifest(result: CrawlResult, algo: str = "sha256") -> dict:
    """Build a serializable manifest dict from a crawl result."""
    return {
        "version": MANIFEST_VERSION,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "root": result.root,
        "hash_algo": algo,
        "files": {
            entry.rel_path: {"hash": entry.digest, "size": entry.size}
            for entry in result.entries
        },
    }


def save_manifest(manifest: dict, path: str | Path) -> None:
    """Write a manifest dict to disk as pretty-printed JSON."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2, sort_keys=True)
        fh.write("\n")


def load_manifest(path: str | Path) -> dict:
    """Load a manifest dict from disk."""
    manifest_path = Path(path)
    if not manifest_path.exists():
        raise FileNotFoundError(f"Manifest not found: {path}")
    with manifest_path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def diff_manifests(old: dict, new: dict) -> ManifestDiff:
    """Compute added/removed/changed/unchanged files between two manifests."""
    old_files: Dict[str, dict] = old.get("files", {})
    new_files: Dict[str, dict] = new.get("files", {})

    old_keys = set(old_files.keys())
    new_keys = set(new_files.keys())

    added = sorted(new_keys - old_keys)
    removed = sorted(old_keys - new_keys)

    changed = sorted(
        key
        for key in old_keys & new_keys
        if old_files[key].get("hash") != new_files[key].get("hash")
    )
    unchanged = sorted(
        key
        for key in old_keys & new_keys
        if old_files[key].get("hash") == new_files[key].get("hash")
    )

    return ManifestDiff(added=added, removed=removed, changed=changed, unchanged=unchanged)
