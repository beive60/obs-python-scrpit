# OBS Python Script Template

This repository is designed to be used as a GitHub Template Repository for OBS Studio Python development. It exposes a clean frontend template surface while delegating tooling capabilities to the backend PyPI package `obs-scripting-env`.

## Template Frontend Design

- `.venv` and cache artifacts are excluded by default via `.gitignore`.
- `.ruff.toml` is preconfigured for strict linting and formatting.
- GitHub Actions CI is prewired in `.github/workflows/ci.yml`.

After enabling this repository as a template in GitHub settings, developers can click Use this template to provision a ready-to-run project without manual bootstrap steps.

## Backend Tooling Package

`pyproject.toml` defines `obs-scripting-env` under `tool.uv.dev-dependencies`.
When a developer clones the generated repository and executes `uv sync --dev`, uv installs the backend package and exposes its CLI tools in the local environment.
For this template, the package source is pinned through `tool.uv.sources` so installation is deterministic in CI and local bootstrap.

## Setup

Initialize or refresh the local development environment:

```bash
uv venv
uv sync --dev
```

## CLI Operations

The CLI command resolves the active uv environment and writes the path into the standard OBS Studio `global.ini` file.

```bash
uv run obs-py-env link
```

By default, the command updates the Python section in the user's OBS configuration under `%APPDATA%\obs-studio\basic\global.ini`.

Use the stub generation command against Doxygen XML output when needed:

```bash
uv run python scripts/generate_stubs.py <path-to-doxygen-xml-directory>
```

## Tests

Set `OBS_TEST_MODE=1` so the test bootstrap injects a `MagicMock` replacement for `obspython`.

```bash
set OBS_TEST_MODE=1
uv run pytest
```

## Linting

```bash
uv run ruff check .
uv run ruff format .
```

## Pre-commit

Install hook environments and register the Git hook:

```bash
uv sync --dev
uv run pre-commit install
```

Run all configured hooks manually:

```bash
uv run pre-commit run --all-files
```

## Sample Script Usage

```bash
uv run python -c "import sys; print(sys.base_exec_prefix)"
```

Set the displayed path to OBS Studio > Tools > Scripts > Python Settings > Python Install Path (64bit)
