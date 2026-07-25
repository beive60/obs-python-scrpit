"""CLI entry points for OBS Studio Python environment operations."""

from __future__ import annotations

import argparse
import configparser
import os
import sys
from pathlib import Path

OBS_GLOBAL_INI_RELATIVE_PATH = Path("obs-studio") / "basic" / "global.ini"


def get_uv_environment_path() -> Path:
    """Resolve the active uv-managed virtual environment path."""

    virtual_env = os.environ.get("VIRTUAL_ENV")
    if virtual_env:
        return Path(virtual_env)

    project_environment = os.environ.get("UV_PROJECT_ENVIRONMENT")
    if project_environment:
        return Path(project_environment)

    return Path.cwd() / ".venv"


def get_obs_global_ini_path() -> Path:
    """Resolve the OBS global.ini path for the current user profile."""

    appdata = os.environ.get("APPDATA")
    if appdata:
        return Path(appdata) / OBS_GLOBAL_INI_RELATIVE_PATH

    return Path.home() / "AppData" / "Roaming" / OBS_GLOBAL_INI_RELATIVE_PATH


def update_obs_python_path(global_ini_path: Path, environment_path: Path) -> None:
    """Write the Python interpreter path fields into OBS global.ini."""

    config = configparser.ConfigParser()
    config.optionxform = str

    if global_ini_path.exists():
        config.read(global_ini_path, encoding="utf-8")

    config.setdefault("Python", {})
    config["Python"]["Path32bit"] = str(environment_path)
    config["Python"]["Path64bit"] = str(environment_path)

    global_ini_path.parent.mkdir(parents=True, exist_ok=True)
    with global_ini_path.open("w", encoding="utf-8") as stream:
        config.write(stream)


def command_link() -> int:
    """Link the active uv virtual environment into OBS Python configuration."""

    environment_path = get_uv_environment_path()
    global_ini_path = get_obs_global_ini_path()
    update_obs_python_path(global_ini_path, environment_path)

    print(f"Linked OBS Python path to {environment_path}")
    print(f"Updated {global_ini_path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    """Construct the CLI parser for OBS environment operations."""

    parser = argparse.ArgumentParser(prog="obs-py-env")
    subcommands = parser.add_subparsers(dest="command", required=True)
    subcommands.add_parser("link", help="Link active uv environment to OBS")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Dispatch CLI commands for non-interactive execution."""

    arguments = sys.argv[1:] if argv is None else argv
    parsed = build_parser().parse_args(arguments)

    if parsed.command == "link":
        return command_link()

    raise ValueError(f"Unsupported command: {parsed.command}")
