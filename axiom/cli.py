from __future__ import annotations

import argparse
import json
import sys

from .config import CacheflowConfig
from .crawler import crawl
from .logger import get_logger
from .manifest import (
    build_manifest,
    diff_manifests,
    load_manifest,
    save_manifest,
)

__version__ = "1.0.0"

logger = get_logger(__name__)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="cacheflow",
        description="Crawl a site/directory, hash files, and track changes using manifests.",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"cacheflow {__version__}"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    build = subparsers.add_parser(
        "build",
        help="Build a manifest"
    )
    build.add_argument("root")
    build.add_argument(
        "-o",
        "--output",
        default=".cacheflow/manifest.json"
    )
    build.add_argument("--config")
    build.add_argument(
        "--algo",
        default="sha256",
        choices=["sha256", "sha1", "md5"]
    )

    diff = subparsers.add_parser(
        "diff",
        help="Compare manifests"
    )
    diff.add_argument("old")
    diff.add_argument("new")
    diff.add_argument("--json", action="store_true")

    check = subparsers.add_parser(
        "check",
        help="Check changes"
    )
    check.add_argument("root")
    check.add_argument("manifest")
    check.add_argument("--config")
    check.add_argument("--fail-on-change", action="store_true")

    return parser


def _cmd_build(args):
    config = CacheflowConfig.load(args.config)
    config.root = args.root
    config.hash_algo = args.algo

    result = crawl(config)
    manifest = build_manifest(result, algo=config.hash_algo)

    save_manifest(manifest, args.output)

    logger.info(
        "Manifest written: %s",
        args.output
    )

    return 0


def _cmd_diff(args):
    old = load_manifest(args.old)
    new = load_manifest(args.new)

    diff = diff_manifests(old, new)

    if args.json:
        print(json.dumps(diff.__dict__, indent=2))
    else:
        print(diff.summary())

    return 1 if diff.has_changes else 0


def _cmd_check(args):
    config = CacheflowConfig.load(args.config)
    config.root = args.root

    old = load_manifest(args.manifest)

    result = crawl(config)
    new = build_manifest(
        result,
        algo=old.get("hash_algo", config.hash_algo)
    )

    diff = diff_manifests(old, new)

    print(diff.summary())

    return 1 if args.fail_on_change and diff.has_changes else 0


def main(argv=None):
    parser = _build_parser()
    args = parser.parse_args(argv)

    commands = {
        "build": _cmd_build,
        "diff": _cmd_diff,
        "check": _cmd_check,
    }

    return commands[args.command](args)


if __name__ == "__main__":
    sys.exit(main())