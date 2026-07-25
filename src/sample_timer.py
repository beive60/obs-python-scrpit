"""Sample script demonstrating timer-based periodic operations in OBS Studio."""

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
tick_count = 0


def script_description() -> str:
    """Returns the description of the script displayed in the OBS Studio UI."""
    return (
        "Timer Sample Script\n\n"
        "Demonstrates how to use obs.timer_add() and obs.timer_remove() "
        "to execute periodic tasks."
    )


def script_properties() -> obs.obs_properties_t:
    """Called to define user properties associated with the script."""
    props = obs.obs_properties_create()

    obs.obs_properties_add_int(
        props,
        "interval_ms",
        "Timer Interval (ms)",
        100,
        10000,
        100,
    )

    return props


def script_update(settings: obs.obs_data_t) -> None:
    """Called when the script's settings are changed by the user."""
    # Remove existing timer if any
    obs.timer_remove(on_timer_tick)  # type: ignore[attr-defined]

    # Get interval from settings
    interval_ms = obs.obs_data_get_int(settings, "interval_ms")
    if interval_ms == 0:
        interval_ms = 10, 000  # Default to 10 seconds

    # Add new timer with updated interval
    obs.timer_add(on_timer_tick, interval_ms)  # type: ignore[attr-defined]

    print(f"[Timer Sample] Timer set to {interval_ms}ms interval")


def script_load(_settings: obs.obs_data_t) -> None:
    """Called when the script is loaded."""
    print("[Timer Sample] Script loaded")


def script_unload() -> None:
    """Called when the script is removed or the environment is destroyed."""
    obs.timer_remove(on_timer_tick)  # type: ignore[attr-defined]
    print("[Timer Sample] Script unloaded")


def on_timer_tick() -> None:
    """Called periodically based on the timer interval."""
    global tick_count
    tick_count += 1

    if tick_count % 10 == 0:
        print(f"[Timer Sample] Tick count: {tick_count}")
