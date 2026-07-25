"""OBS Studio stub package metadata and utility helpers."""

from __future__ import annotations

from pathlib import Path


def get_obspython_stub_path() -> Path:
    """Return the path to the bundled obspython stub file."""

    return Path(__file__).with_name("obspython.pyi")


__all__ = ["get_obspython_stub_path"]
