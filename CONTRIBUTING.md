# Contributing to cacheflow

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Running tests

```bash
pytest -v --cov=cacheflow
```

## Guidelines

- Keep modules dependency-free where reasonable (stdlib only).
- Add or update tests alongside any behavior change in `cacheflow/`.
- Run the sample-site CLI flow (`build` → edit a file → `check`) as a smoke test
  before opening a PR.
- Update `CHANGELOG.md` for user-facing changes.
