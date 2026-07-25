"""Sample script demonstrating frontend event hooks in OBS Studio."""

from __future__ import annotations

import os
import sys

venv_packages = os.path.abspath(
    os.path.join(os.path.dirname(__file__), ".venv", "Lib", "site-packages")
)

if venv_packages not in sys.path:
    sys.path.insert(0, venv_packages)

import obspython as obs  # noqa: E402


def script_description() -> str:
    """Returns the description of the script displayed in the OBS Studio UI."""
    return (
        "Frontend Event Hook Sample\n\n"
        "Demonstrates how to register callbacks for OBS Studio frontend events "
        "such as streaming started/stopped, recording started/stopped, etc."
    )


def script_load(_settings: obs.obs_data_t) -> None:
    """Called when the script is loaded."""
    # Register event callbacks
    obs.obs_frontend_add_event_callback(on_frontend_event, None)
    print("[Frontend Event Sample] Event hooks registered")


def script_unload() -> None:
    """Called when the script is removed or the environment is destroyed."""
    # Unregister event callbacks
    obs.obs_frontend_remove_event_callback(on_frontend_event, None)
    print("[Frontend Event Sample] Event hooks removed")


def on_frontend_event(event: int) -> None:
    """Called when a frontend event occurs.

    Args:
        event: The event type identifier from obs.OBS_FRONTEND_EVENT_*
    """
    event_name = get_event_name(event)

    if event == obs.OBS_FRONTEND_EVENT_STREAMING_STARTING:
        print("[Frontend Event Sample] Streaming is starting...")
    elif event == obs.OBS_FRONTEND_EVENT_STREAMING_STARTED:
        print("[Frontend Event Sample] Streaming started!")
    elif event == obs.OBS_FRONTEND_EVENT_STREAMING_STOPPING:
        print("[Frontend Event Sample] Streaming is stopping...")
    elif event == obs.OBS_FRONTEND_EVENT_STREAMING_STOPPED:
        print("[Frontend Event Sample] Streaming stopped!")

    elif event == obs.OBS_FRONTEND_EVENT_RECORDING_STARTING:
        print("[Frontend Event Sample] Recording is starting...")
    elif event == obs.OBS_FRONTEND_EVENT_RECORDING_STARTED:
        print("[Frontend Event Sample] Recording started!")
    elif event == obs.OBS_FRONTEND_EVENT_RECORDING_STOPPING:
        print("[Frontend Event Sample] Recording is stopping...")
    elif event == obs.OBS_FRONTEND_EVENT_RECORDING_STOPPED:
        print("[Frontend Event Sample] Recording stopped!")

    elif event == obs.OBS_FRONTEND_EVENT_SCENE_CHANGED:
        current_scene = obs.obs_frontend_get_current_scene()
        if current_scene:
            scene_name = obs.obs_source_get_name(current_scene)
            print(f"[Frontend Event Sample] Scene changed to: {scene_name}")
            obs.obs_source_release(current_scene)

    elif event == obs.OBS_FRONTEND_EVENT_PROFILE_CHANGED:
        print("[Frontend Event Sample] Profile changed")

    elif event == obs.OBS_FRONTEND_EVENT_SCENE_COLLECTION_CHANGED:
        print("[Frontend Event Sample] Scene collection changed")

    else:
        print(f"[Frontend Event Sample] Event triggered: {event_name} ({event})")


def get_event_name(event: int) -> str:
    """Get a human-readable name for an event type."""
    event_names: dict[int, str] = {
        obs.OBS_FRONTEND_EVENT_STREAMING_STARTING: "STREAMING_STARTING",
        obs.OBS_FRONTEND_EVENT_STREAMING_STARTED: "STREAMING_STARTED",
        obs.OBS_FRONTEND_EVENT_STREAMING_STOPPING: "STREAMING_STOPPING",
        obs.OBS_FRONTEND_EVENT_STREAMING_STOPPED: "STREAMING_STOPPED",
        obs.OBS_FRONTEND_EVENT_RECORDING_STARTING: "RECORDING_STARTING",
        obs.OBS_FRONTEND_EVENT_RECORDING_STARTED: "RECORDING_STARTED",
        obs.OBS_FRONTEND_EVENT_RECORDING_STOPPING: "RECORDING_STOPPING",
        obs.OBS_FRONTEND_EVENT_RECORDING_STOPPED: "RECORDING_STOPPED",
        obs.OBS_FRONTEND_EVENT_SCENE_CHANGED: "SCENE_CHANGED",
        obs.OBS_FRONTEND_EVENT_SCENE_COLLECTION_CHANGED: "SCENE_COLLECTION_CHANGED",
        obs.OBS_FRONTEND_EVENT_PROFILE_CHANGED: "PROFILE_CHANGED",
    }
    return event_names.get(event, "UNKNOWN")
