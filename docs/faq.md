# FAQ

**Does cacheflow crawl live URLs, or only local directories?**
Only local directories in this version — it's intentionally dependency-free.
Fetching remote URLs would be a natural extension (e.g. via `urllib` or
`requests`) in `crawler.py`.

**Why regex parsing instead of an HTML parser library?**
To keep the package stdlib-only for easy testing/installation. Swap in
`html.parser` or `BeautifulSoup` in `parser.py` if you need stricter parsing.

**How do I add a new hash algorithm?**
Add it to `_SUPPORTED_ALGOS` in `hashing.py` — anything supported by
`hashlib.new()` will work.

**How do I ignore more directories or extensions?**
Edit `exclude_dirs` / `include_ext` in a config JSON file, or construct a
`CacheflowConfig` directly if using cacheflow as a library.
