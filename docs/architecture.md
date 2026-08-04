# Architecture

```
config.py     -> CacheflowConfig: root dir, include/exclude rules, hash algo
utils.py      -> file-walking + path helpers
hashing.py    -> sha256/sha1/md5 for bytes, text, and files
parser.py     -> regex-based HTML/CSS link extraction
crawler.py    -> ties config + utils + hashing + parser together -> CrawlResult
manifest.py   -> CrawlResult -> manifest dict; save/load/diff manifests
cli.py        -> argparse front-end exposing build / diff / check
```

## Data flow

1. `crawler.crawl(config)` walks `config.root`, filtering by extension/excluded dirs.
2. Each file is hashed (`hashing.hash_file`) and parsed (`parser.parse_file`).
3. `manifest.build_manifest(result)` turns the crawl into a serializable dict
   keyed by relative path -> `{hash, size}`.
4. `manifest.diff_manifests(old, new)` compares two manifests and classifies
   every path as added / removed / changed / unchanged.

This mirrors a typical static-site cache-busting pipeline: build once, store
the manifest, then re-crawl later and diff to know exactly which assets need
their cache invalidated.
