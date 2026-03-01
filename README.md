# helm-values-sorter

Sort a Helm `values.yaml` file according to the key order defined in a `default.yaml`. Warns on unknown keys.

## Development

Install dependencies.
```bash
uv sync
```

Run tests.
```bash
uv run pytest
```

Run locally without installing.
```bash
uv run helm-values-sort \
  --default default.yaml \
  --values values.yaml
```

Static checks.
```bash
uv run ruff check .
```

## Installation
Install to PATH.
```bash
uv tool install .

# start using the tool
helm-values-sort
helm-values-sort default.yaml values.yaml
```
