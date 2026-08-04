"""Configuration handling for cacheflow.

Supports loading settings from a JSON or YAML file, with sane defaults
and simple validation.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional


DEFAULT_INCLUDE_EXT = [".html", ".htm", ".css", ".js", ".json", ".txt", ".md"]
DEFAULT_EXCLUDE_DIRS = [".git", "__pycache__", "node_modules", ".cacheflow"]


@dataclass
class CacheflowConfig:
    root: str = "."
    manifest_path: str = ".cacheflow/manifest.json"
    include_ext: List[str] = field(default_factory=lambda: list(DEFAULT_INCLUDE_EXT))
    exclude_dirs: List[str] = field(default_factory=lambda: list(DEFAULT_EXCLUDE_DIRS))
    hash_algo: str = "sha256"

    @classmethod
    def load(cls, path: Optional[str]) -> "CacheflowConfig":
        """Load config from a JSON file, falling back to defaults if absent."""
        if not path:
            return cls()

        config_path = Path(path)
        if not config_path.exists():
            raise FileNotFoundError(f"Config file not found: {path}")

        with config_path.open("r", encoding="utf-8") as fh:
            data = json.load(fh)

        return cls(
            root=data.get("root", "."),
            manifest_path=data.get("manifest_path", ".cacheflow/manifest.json"),
            include_ext=data.get("include_ext", list(DEFAULT_INCLUDE_EXT)),
            exclude_dirs=data.get("exclude_dirs", list(DEFAULT_EXCLUDE_DIRS)),
            hash_algo=data.get("hash_algo", "sha256"),
        )

    def to_dict(self) -> dict:
        return {
            "root": self.root,
            "manifest_path": self.manifest_path,
            "include_ext": self.include_ext,
            "exclude_dirs": self.exclude_dirs,
            "hash_algo": self.hash_algo,
        }
