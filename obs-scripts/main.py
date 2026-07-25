from __future__ import annotations

import os
import sys

venv_packages = os.path.abspath(
    os.path.join(os.path.dirname(__file__), ".venv", "Lib", "site-packages")
)

if venv_packages not in sys.path:
    sys.path.insert(0, venv_packages)

# From this point on, third-party libraries installed in .venv become available
import obspython as obs  # noqa: E402  # Import after sys.path update to avoid shadowing 'scripts' with 'tests/scripts'.


def script_description() -> str:
    """
    Returns the description of the script displayed in the OBS Studio UI.
    """
    return (
        "Minimal OBS Studio Python boilerplate.\n\n"
        "This script demonstrates basic property registration and standard "
        "lifecycle hooks utilizing strict type definitions."
    )


def script_properties() -> obs.obs_properties_t:
    """
    Called to define user properties associated with the script.
    """
    props = obs.obs_properties_create()

    obs.obs_properties_add_text(
        props,
        "target_source_name",
        "Target Source Name",
        obs.OBS_TEXT_DEFAULT,
    )

    return props


def script_update(settings: obs.obs_data_t) -> None:
    """
    Called when the script's settings (properties) are changed by the user.
    """
    source_name = obs.obs_data_get_string(settings, "target_source_name")

    print(
        "[Boilerplate] Configuration updated.",
        f"Target source designated as: '{source_name}'",
    )


def script_unload() -> None:
    """
    Called when the script is removed or the environment is destroyed.
    """
    print("[Boilerplate] Script safely unloaded.")
