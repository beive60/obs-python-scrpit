"""Runtime shim that provides an importable obspython module for local development."""

from __future__ import annotations

import importlib
import os
import sys
from types import ModuleType
from typing import NewType
from unittest.mock import MagicMock

# Type aliases and constants defined for type checking
obs_data_t = NewType("obs_data_t", object)
obs_properties_t = NewType("obs_properties_t", object)
obs_property_t = NewType("obs_property_t", object)
obs_source_t = NewType("obs_source_t", object)
signal_handler_t = NewType("signal_handler_t", object)

OBS_COMBO_TYPE_LIST = 1
OBS_COMBO_FORMAT_STRING = 0
OBS_TEXT_DEFAULT = 0
OBS_FRONTEND_EVENT_STREAMING_STARTED = 1
OBS_FRONTEND_EVENT_SCENE_CHANGED = 2

__all__ = [
    "OBS_COMBO_FORMAT_STRING",
    "OBS_COMBO_TYPE_LIST",
    "OBS_FRONTEND_EVENT_SCENE_CHANGED",
    "OBS_FRONTEND_EVENT_STREAMING_STARTED",
    "OBS_TEXT_DEFAULT",
    # "obs_data_get_string",
    "obs_data_t",
    # "obs_properties_add_text",
    # "obs_properties_create",
    "obs_properties_t",
    "obs_property_t",
    "obs_source_t",
    "signal_handler_t",
]


def _load_obspython_module() -> ModuleType | MagicMock:
    """Load real obspython when available, otherwise provide a test-compatible mock."""

    preloaded = sys.modules.get("obspython")
    if preloaded is not None:
        return preloaded

    try:
        return importlib.import_module("obspython")
    except ModuleNotFoundError:
        if os.environ.get("OBS_TEST_MODE"):
            mock_module = MagicMock(name="obspython")
            sys.modules["obspython"] = mock_module
            return mock_module
        raise


_OBS_MODULE = _load_obspython_module()


# # Explicit function definitions for type checking
# def obs_properties_create() -> obs_properties_t:
#     """Create a new properties object."""
#     return _OBS_MODULE.obs_properties_create()


# def obs_properties_add_text(
#     properties: obs_properties_t,
#     name: str,
#     description: str,
#     text_type: int = OBS_TEXT_DEFAULT,
# ) -> obs_property_t:
#     """Add a text property to the properties object."""
#     return _OBS_MODULE.obs_properties_add_text(properties, name, description, text_type)


# def obs_data_get_string(data: obs_data_t, name: str) -> str:
#     """Get a string value from obs_data."""
#     return _OBS_MODULE.obs_data_get_string(data, name)


def __getattr__(name: str) -> object:
    """Proxy all attribute access to the loaded obspython module object."""

    return getattr(_OBS_MODULE, name)
