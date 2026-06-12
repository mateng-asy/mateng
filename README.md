# mateng

A Python project scaffold for the `mateng` package.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .[dev]
```

## Usage

```powershell
mateng --name Codex
```

## Tests

```powershell
pytest
```

## Project Layout

```text
mateng/
  src/mateng/        Package source code
  tests/             Test suite
  pyproject.toml     Project metadata and tooling
```
