"""Command line tooling for linking uv environments to OBS Studio."""

from __future__ import annotations

import argparse
import configparser
import os
import sys
from pathlib import Path

OBS_GLOBAL_INI_RELATIVE_PATH = Path("obs-studio") / "basic" / "global.ini"


def get_uv_environment_path() -> Path:
    """Return the active uv-managed virtual environment path."""

    virtual_env = os.environ.get("VIRTUAL_ENV")
    if virtual_env:
        return Path(virtual_env)

    project_environment = os.environ.get("UV_PROJECT_ENVIRONMENT")
    if project_environment:
        return Path(project_environment)

    return Path.cwd() / ".venv"


def get_obs_global_ini_path() -> Path:
    """Return the standard OBS Studio global.ini path for the current user
    (Windows only)."""
    if sys.platform != "win32":
        print(
            "Error: This tool currently only supports Windows.",
            file=sys.stderr,
        )
        # Use raise SystemExit to allow for testing of this exit path.
        raise SystemExit(1)

    appdata = os.environ.get("APPDATA")
    if appdata:
        return Path(appdata) / OBS_GLOBAL_INI_RELATIVE_PATH

    # Fallback for unusual configurations where APPDATA is not set
    return Path.home() / "AppData" / "Roaming" / OBS_GLOBAL_INI_RELATIVE_PATH


def update_obs_python_path(global_ini_path: Path, environment_path: Path) -> None:
    """Write the uv environment path into the OBS Python settings.

    This function reads the OBS Studio global.ini file, creates the [Python]
    section if it doesn't exist, and sets both Path32bit and Path64bit to
    the provided virtual environment path.

    Args:
        global_ini_path: The path to the OBS global.ini file.
        environment_path: The path to the Python virtual environment.
    """

    config = configparser.ConfigParser()

    # We use a lambda instead of directly assigning the 'str' class to satisfy
    # Pylance's strict type requirements. Pylance expects a Callable[[str], str],
    # and assigning 'str' causes an overloaded function signature mismatch.
    config.optionxform = lambda optionstr: optionstr
    if global_ini_path.exists():
        config.read(global_ini_path, encoding="utf-8")

    if "Python" not in config:
        config["Python"] = {}

    config["Python"]["Path32bit"] = str(environment_path)
    config["Python"]["Path64bit"] = str(environment_path)

    global_ini_path.parent.mkdir(parents=True, exist_ok=True)
    with global_ini_path.open("w", encoding="utf-8") as handle:
        config.write(handle)


def clear_obs_python_path(global_ini_path: Path) -> None:
    """Remove the Python path settings from the OBS global.ini file."""
    config = configparser.ConfigParser()
    # We use a lambda instead of directly assigning the 'str' class to satisfy
    # Pylance's strict type requirements. Pylance expects a Callable[[str], str],
    # and assigning 'str' causes an overloaded function signature mismatch.
    config.optionxform = lambda optionstr: optionstr
    if not global_ini_path.exists():
        print("global.ini not found. Nothing to do.")
        return

    config.read(global_ini_path, encoding="utf-8")

    if "Python" not in config:
        print("No [Python] section found. Nothing to do.")
        return

    changes_made = False
    if "Path32bit" in config["Python"]:
        del config["Python"]["Path32bit"]
        changes_made = True
    if "Path64bit" in config["Python"]:
        del config["Python"]["Path64bit"]
        changes_made = True

    # If the section is now empty, remove it entirely.
    if not config.items("Python"):
        config.remove_section("Python")

    if changes_made:
        with global_ini_path.open("w", encoding="utf-8") as handle:
            config.write(handle)
        print(f"Cleared Python path settings from {global_ini_path}")
    else:
        print("No Python path settings found to clear.")


def link() -> int:
    """Link the active uv environment to the OBS Studio global.ini file.

    This is the main logic for the 'link' subcommand. It discovers the
    active uv environment and the OBS configuration file, then updates the
    configuration to point to the environment.

    Returns:
        An exit code, 0 for success.
    """

    environment_path = get_uv_environment_path()
    # Check if the resolved path is a valid virtual environment
    if not environment_path.is_dir() or not (environment_path / "pyvenv.cfg").is_file():
        print(
            f"Error: Virtual environment not found at '{environment_path}'",
            file=sys.stderr,
        )
        print(
            "Please ensure a uv environment is active or a .venv directory exists.",
            file=sys.stderr,
        )
        return 1

    global_ini_path = get_obs_global_ini_path()
    update_obs_python_path(global_ini_path, environment_path)
    print(f"Linked OBS Python path to {environment_path}")
    print(f"Updated {global_ini_path}")
    return 0


def unlink() -> int:
    """Unlink the Python environment from the OBS Studio global.ini file."""
    global_ini_path = get_obs_global_ini_path()
    clear_obs_python_path(global_ini_path)
    return 0


def build_parser() -> argparse.ArgumentParser:
    """Create the command line parser for obs-py-env.

    Returns:
        The configured ArgumentParser instance.
    """

    parser = argparse.ArgumentParser(prog="obs-py-env")
    subcommands = parser.add_subparsers(dest="command", required=True)
    subcommands.add_parser("link", help="Link the active uv environment to OBS Studio")
    subcommands.add_parser(
        "unlink", help="Unlink the Python environment from OBS Studio"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Execute the obs-py-env command line interface.

    Args:
        argv: A list of command-line arguments, excluding the script name.
            If None, `sys.argv[1:]` is used.

    Returns:
        An exit code.
    """

    arguments = sys.argv[1:] if argv is None else argv
    parser = build_parser()
    parsed = parser.parse_args(arguments)

    if parsed.command == "link":
        return link()
    if parsed.command == "unlink":
        return unlink()

    parser.error(f"Unsupported command: {parsed.command}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
