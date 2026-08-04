# CacheFlow

`CacheFlow` is a lightweight crawler and file-change tracking tool that scans a local website or directory, hashes matching files, and tracks changes over time using JSON manifests.

It is designed as a simple building block for:

- Cache invalidation workflows
- CI/CD change detection
- File integrity tracking
- Testing crawler, hashing, and CLI-based development patterns

---

# Features

## Crawler

- Recursively scans directories.
- Crawls local sites or file structures.
- Filters files based on extensions.
- Supports excluding unwanted folders.

---

## Parser

Extracts resource references from files:

### HTML

- `href`
- `src`

### CSS

- `url(...)` references

This helps identify linked assets and dependencies.

---

## Hashing

Supports multiple hashing algorithms:

- SHA-256
- SHA-1
- MD5

Features:

- Streams large files efficiently.
- Detects file content changes accurately.
- Provides reliable file comparison.

---

## Manifest Management

CacheFlow uses JSON manifests to track file states.

Supported operations:

- Build manifests
- Save manifests
- Load existing manifests
- Compare changes between manifests

Detects:

- Added files
- Removed files
- Modified files
- Unchanged files

---

# CLI Commands

CacheFlow provides command-line operations:

| Command | Description |
|---------|-------------|
| `build` | Creates a new file manifest |
| `diff` | Compares manifests and shows changes |
| `check` | Validates current files against a manifest |

---

# Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Running CacheFlow

Start CacheFlow:

```bash
python run.py
```

# Error Debugging Guidelines

If you encounter errors while running CacheFlow:

1. Follow the documented error-solving procedure provided with the project.
2. Do not apply alternative fixes that modify the core workflow unless they are approved.
3. Unverified changes may cause unexpected behavior or break the main codebase.
4. Follow the development troubleshooting process before making any modifications.

Maintaining the original workflow ensures stability, consistency, and compatibility with the project environment.

---

# Development Notes

When modifying CacheFlow:

- Keep existing workflows unchanged unless required.
- Test changes before integrating them.
- Avoid introducing unverified dependencies.
- Follow the existing project structure and coding patterns.

---

# License and Certification

This project is licensed and protected under a signed certification authority.

Changes outside the documented development process may affect compatibility, stability, and certification compliance.

---

# Support

For issues:

1. Review the error message carefully.
2. Follow the debugging guidelines.
3. Verify the environment and dependencies.
4. Apply fixes according to the project troubleshooting process.