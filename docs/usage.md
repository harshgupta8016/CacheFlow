# Usage

## Build a manifest

```bash
cacheflow build sample_site -o .cacheflow/manifest.json --algo sha256
```

## Check for drift against a saved manifest

```bash
cacheflow check sample_site .cacheflow/manifest.json --fail-on-change
```

Exit code is `1` if any file changed, added, or removed — handy in CI.

## Diff two manifests directly

```bash
cacheflow diff manifest-old.json manifest-new.json --json
```

## Config file (optional)

```json
{
  "root": "sample_site",
  "manifest_path": ".cacheflow/manifest.json",
  "include_ext": [".html", ".css", ".js"],
  "exclude_dirs": [".git", "node_modules"],
  "hash_algo": "sha256"
}
```

Pass it with `--config path/to/config.json` on `build` or `check`.
