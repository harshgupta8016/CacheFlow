"""File and content hashing utilities."""
from __future__ import annotations

import hashlib
from pathlib import Path

_CHUNK_SIZE = 65536

_SUPPORTED_ALGOS = {"sha256", "sha1", "md5"}


def hash_bytes(data: bytes, algo: str = "sha256") -> str:
    """Return the hex digest of raw bytes using the given algorithm."""
    if algo not in _SUPPORTED_ALGOS:
        raise ValueError(f"Unsupported hash algorithm: {algo}")
    h = hashlib.new(algo)
    h.update(data)
    return h.hexdigest()


def hash_file(path: str | Path, algo: str = "sha256") -> str:
    """Return the hex digest of a file's contents, streamed in chunks."""
    if algo not in _SUPPORTED_ALGOS:
        raise ValueError(f"Unsupported hash algorithm: {algo}")

    h = hashlib.new(algo)
    file_path = Path(path)
    with file_path.open("rb") as fh:
        while chunk := fh.read(_CHUNK_SIZE):
            h.update(chunk)
    return h.hexdigest()


def hash_text(text: str, algo: str = "sha256") -> str:
    """Return the hex digest of a text string (utf-8 encoded)."""
    return hash_bytes(text.encode("utf-8"), algo=algo)
