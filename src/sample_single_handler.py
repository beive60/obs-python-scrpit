"""Sample script demonstrating signal handler for a specific source in OBS Studio."""

from __future__ import annotations

import os
import sys

venv_packages = os.path.abspath(
    os.path.join(os.path.dirname(__file__), ".venv", "Lib", "site-packages")
)

if venv_packages not in sys.path:
    sys.path.insert(0, venv_packages)

import obspython as obs  # noqa: E402

# Global state
current_source = None
signal_handler = None


def script_description() -> str:
    """Returns the description of the script displayed in the OBS Studio UI."""
    return (
        "Single Source Signal Handler Sample\n\n"
        "Demonstrates how to attach a signal handler to a specific source "
        "and respond to events like show/hide, activate/deactivate."
    )


def script_properties() -> obs.obs_properties_t:
    """Called to define user properties associated with the script."""
    props = obs.obs_properties_create()

    # Create a list of all available sources
    source_list = obs.obs_properties_add_list(
        props,
        "source_name",
        "Target Source",
        obs.OBS_COMBO_TYPE_EDITABLE,
        obs.OBS_COMBO_FORMAT_STRING,
    )

    # Populate with current sources
    sources = obs.obs_enum_sources()  # type: ignore[attr-defined]
    if sources:
        for source in sources:  # type: ignore[misc]
            name = obs.obs_source_get_name(source)  # type: ignore[arg-type]
            obs.obs_property_list_add_string(source_list, name, name)
        obs.source_list_release(sources)  # type: ignore[attr-defined]

    return props


def script_update(settings: obs.obs_data_t) -> None:
    """Called when the script's settings are changed by the user."""
    global current_source, signal_handler

    # Disconnect previous handler
    disconnect_source()

    # Get new source name
    source_name = obs.obs_data_get_string(settings, "source_name")
    if not source_name:
        return

    # Get source and connect handler
    source = obs.obs_get_source_by_name(source_name)
    if source:
        current_source = source
        signal_handler = obs.obs_source_get_signal_handler(source)

        # Connect to various signals
        obs.signal_handler_connect(  # type: ignore[attr-defined]
            signal_handler, "show", on_source_show
        )
        obs.signal_handler_connect(  # type: ignore[attr-defined]
            signal_handler, "hide", on_source_hide
        )
        obs.signal_handler_connect(  # type: ignore[attr-defined]
            signal_handler, "activate", on_source_activate
        )
        obs.signal_handler_connect(  # type: ignore[attr-defined]
            signal_handler, "deactivate", on_source_deactivate
        )

        print(f"[Signal Handler Sample] Connected to source: {source_name}")
    else:
        print(f"[Signal Handler Sample] Source not found: {source_name}")


def script_unload() -> None:
    """Called when the script is removed or the environment is destroyed."""
    disconnect_source()
    print("[Signal Handler Sample] Script unloaded")


def disconnect_source() -> None:
    """Disconnect signal handlers from the current source."""
    global current_source, signal_handler

    if signal_handler:
        obs.signal_handler_disconnect(  # type: ignore[attr-defined]
            signal_handler, "show", on_source_show
        )
        obs.signal_handler_disconnect(  # type: ignore[attr-defined]
            signal_handler, "hide", on_source_hide
        )
        obs.signal_handler_disconnect(  # type: ignore[attr-defined]
            signal_handler, "activate", on_source_activate
        )
        obs.signal_handler_disconnect(  # type: ignore[attr-defined]
            signal_handler, "deactivate", on_source_deactivate
        )
        signal_handler = None

    if current_source:
        obs.obs_source_release(current_source)
        current_source = None


def on_source_show(_calldata: object) -> None:
    """Called when the source becomes visible."""
    print("[Signal Handler Sample] Source shown")


def on_source_hide(_calldata: object) -> None:
    """Called when the source becomes hidden."""
    print("[Signal Handler Sample] Source hidden")


def on_source_activate(_calldata: object) -> None:
    """Called when the source is activated."""
    print("[Signal Handler Sample] Source activated")


def on_source_deactivate(_calldata: object) -> None:
    """Called when the source is deactivated."""
    print("[Signal Handler Sample] Source deactivated")
