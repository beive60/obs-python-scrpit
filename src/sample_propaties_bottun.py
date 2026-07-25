"""Sample script demonstrating button properties in OBS Studio."""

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
button_click_count = 0


def script_description() -> str:
    """Returns the description of the script displayed in the OBS Studio UI."""
    return (
        "Button Property Sample\n\n"
        "Demonstrates how to add clickable buttons to script properties "
        "and handle button click events."
    )


def script_properties() -> obs.obs_properties_t:
    """Called to define user properties associated with the script."""
    props = obs.obs_properties_create()

    # Add text input
    obs.obs_properties_add_text(
        props,
        "message_text",
        "Message Text",
        obs.OBS_TEXT_DEFAULT,
    )

    # Add a button that prints a message
    obs.obs_properties_add_button(  # type: ignore[attr-defined]
        props,
        "print_button",
        "Print Message",
        on_print_button_clicked,
    )

    # Add a button that counts clicks
    obs.obs_properties_add_button(  # type: ignore[attr-defined]
        props,
        "count_button",
        "Count Clicks",
        on_count_button_clicked,
    )

    # Add a button that lists all sources
    obs.obs_properties_add_button(  # type: ignore[attr-defined]
        props,
        "list_sources_button",
        "List All Sources",
        on_list_sources_clicked,
    )

    # Add info text
    obs.obs_properties_add_text(
        props,
        "info_text",
        "Click Counter",
        obs.OBS_TEXT_INFO,
    )

    return props


def script_update(settings: obs.obs_data_t) -> None:
    """Called when the script's settings are changed by the user."""
    message = obs.obs_data_get_string(settings, "message_text")
    if message:
        print(f"[Button Sample] Message updated: {message}")


def on_print_button_clicked(
    props: obs.obs_properties_t, _property: obs.obs_property_t
) -> bool:
    """Callback for the print button.

    Returns:
        True to refresh the properties UI, False otherwise.
    """
    # Get the current settings
    settings = obs.obs_data_create()
    obs.obs_properties_apply_settings(props, settings)

    message = obs.obs_data_get_string(settings, "message_text")
    if message:
        print(f"[Button Sample] Button clicked! Message: {message}")
    else:
        print("[Button Sample] Button clicked! (No message set)")

    obs.obs_data_release(settings)
    return False


def on_count_button_clicked(
    props: obs.obs_properties_t, _property: obs.obs_property_t
) -> bool:
    """Callback for the count button.

    Returns:
        True to refresh the properties UI, False otherwise.
    """
    global button_click_count

    button_click_count += 1
    print(f"[Button Sample] Click count: {button_click_count}")

    # Update the info text property
    info_prop = obs.obs_properties_get(props, "info_text")
    if info_prop:
        obs.obs_property_set_description(
            info_prop, f"Click Counter: {button_click_count}"
        )

    # Return True to refresh the properties UI
    return True


def on_list_sources_clicked(
    _props: obs.obs_properties_t, _property: obs.obs_property_t
) -> bool:
    """Callback for the list sources button.

    Returns:
        True to refresh the properties UI, False otherwise.
    """
    print("[Button Sample] Listing all sources:")

    sources = obs.obs_enum_sources()  # type: ignore[attr-defined]
    if sources:
        for i, source in enumerate(sources, 1):  # type: ignore[arg-type]
            name = obs.obs_source_get_name(source)  # type: ignore[arg-type]
            source_type = obs.obs_source_get_type(source)  # type: ignore[arg-type]
            type_name = (
                "Input" if source_type == obs.OBS_SOURCE_TYPE_INPUT else "Scene/Filter"
            )
            print(f"  {i}. {name} ({type_name})")
        obs.source_list_release(sources)  # type: ignore[attr-defined]
    else:
        print("  No sources found")

    return False
