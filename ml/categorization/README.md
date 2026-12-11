# Categorization (ML)

**English** | [Русский](README.ru.md)

For the service architecture and data model specification, see [docs/categorization.md](../../docs/categorization.md).

## Setup

Requires [`uv`](https://docs.astral.sh/uv/).

```bash
cd ml/categorization
uv sync
uv run pytest
```

## Downloading data

```bash
uv run python scripts/download_data.py --food-pages 10 --page-size 100
```
