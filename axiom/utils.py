"""Shared helper utilities."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Iterable, List


def iter_files(
    root: str | Path,
    include_ext: Iterable[str] | None = None,
    exclude_dirs: Iterable[str] | None = None,
) -> List[Path]:
    """Walk a directory tree and return matching file paths, sorted for determinism."""
    root_path = Path(root)
    exclude_dirs = set(exclude_dirs or [])
    include_ext = set(e.lower() for e in include_ext) if include_ext else None

    matches: List[Path] = []
    for dirpath, dirnames, filenames in os.walk(root_path):
        dirnames[:] = [d for d in dirnames if d not in exclude_dirs]
        for filename in filenames:
            file_path = Path(dirpath) / filename
            if include_ext is not None and file_path.suffix.lower() not in include_ext:
                continue
            matches.append(file_path)

    return sorted(matches)


def relative_path(path: str | Path, root: str | Path) -> str:
    """Return a POSIX-style path relative to root, for stable manifest keys."""
    return Path(path).resolve().relative_to(Path(root).resolve()).as_posix()


def human_size(num_bytes: int) -> str:
    """Format a byte count as a human-readable string."""
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024.0:
            return f"{size:.1f}{unit}"
        size /= 1024.0
    return f"{size:.1f}PB"
