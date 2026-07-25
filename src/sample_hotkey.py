"""Sample script demonstrating hotkey registration in OBS Studio."""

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
hotkey_id = obs.OBS_INVALID_HOTKEY_ID  # type: ignore[attr-defined]
custom_message = ""


def script_description() -> str:
    """Returns the description of the script displayed in the OBS Studio UI."""
    return (
        "Hotkey Sample Script\n\n"
        "Demonstrates how to register and handle custom hotkeys. "
        "Press the configured hotkey to trigger an action."
    )


def script_properties() -> obs.obs_properties_t:
    """Called to define user properties associated with the script."""
    props = obs.obs_properties_create()

    obs.obs_properties_add_text(
        props,
        "message",
        "Message to Display",
        obs.OBS_TEXT_DEFAULT,
    )

    return props


def script_load(settings: obs.obs_data_t) -> None:
    """Called when the script is loaded."""
    global hotkey_id

    # Register hotkey
    hotkey_id = obs.obs_hotkey_register_frontend(  # type: ignore[attr-defined]
        "sample_hotkey.trigger",
        "Sample Hotkey Trigger",
        on_hotkey_pressed,
    )

    # Load saved hotkey bindings
    hotkey_save_array = obs.obs_data_get_array(settings, "sample_hotkey")
    obs.obs_hotkey_load(hotkey_id, hotkey_save_array)
    obs.obs_data_array_release(hotkey_save_array)

    print("[Hotkey Sample] Hotkey registered")


def script_update(settings: obs.obs_data_t) -> None:
    """Called when the script settings are updated."""
    global custom_message

    # Load the custom message from settings
    custom_message = obs.obs_data_get_string(settings, "message")
    if custom_message:
        print(f"[Hotkey Sample] Message updated: {custom_message}")


def script_save(settings: obs.obs_data_t) -> None:
    """Called when the script settings need to be saved."""
    global hotkey_id

    # Save hotkey bindings
    hotkey_save_array = obs.obs_hotkey_save(hotkey_id)
    obs.obs_data_set_array(settings, "sample_hotkey", hotkey_save_array)
    obs.obs_data_array_release(hotkey_save_array)


def script_unload() -> None:
    """Called when the script is removed or the environment is destroyed."""
    print("[Hotkey Sample] Script unloaded")


def on_hotkey_pressed(pressed: bool) -> None:
    """Called when the registered hotkey is pressed or released."""
    if pressed:
        # Get current settings
        settings = obs.obs_frontend_get_current_scene()
        if settings:
            scene_name = obs.obs_source_get_name(settings)
            obs.obs_source_release(settings)

            # Include custom message if set
            if custom_message:
                print(f"[Hotkey Sample] {custom_message} (Current scene: {scene_name})")
            else:
                print(f"[Hotkey Sample] Hotkey pressed! Current scene: {scene_name}")
        else:
            # Include custom message if set
            if custom_message:
                print(f"[Hotkey Sample] {custom_message}")
            else:
                print("[Hotkey Sample] Hotkey pressed!")
