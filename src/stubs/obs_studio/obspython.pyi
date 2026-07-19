"""Auto-generated obspython typing stubs from Doxygen XML."""

from typing import Any, NewType

obs_canvas_t = NewType("obs_canvas_t", object)
obs_data_array_t = NewType("obs_data_array_t", object)
obs_data_item_t = NewType("obs_data_item_t", object)
obs_data_t = NewType("obs_data_t", object)
obs_display_t = NewType("obs_display_t", object)
obs_encoder_group_t = NewType("obs_encoder_group_t", object)
obs_encoder_t = NewType("obs_encoder_t", object)
obs_fader_t = NewType("obs_fader_t", object)
obs_hotkey_binding_t = NewType("obs_hotkey_binding_t", object)
obs_hotkey_name_map_item_t = NewType("obs_hotkey_name_map_item_t", object)
obs_hotkey_pair_t = NewType("obs_hotkey_pair_t", object)
obs_hotkey_t = NewType("obs_hotkey_t", object)
obs_hotkeys_platform_t = NewType("obs_hotkeys_platform_t", object)
obs_key_combination_t = NewType("obs_key_combination_t", object)
obs_missing_file_t = NewType("obs_missing_file_t", object)
obs_missing_files_t = NewType("obs_missing_files_t", object)
obs_module_t = NewType("obs_module_t", object)
obs_object_t = NewType("obs_object_t", object)
obs_output_t = NewType("obs_output_t", object)
obs_properties_t = NewType("obs_properties_t", object)
obs_property_t = NewType("obs_property_t", object)
obs_scene_item_ptr_array_t = NewType("obs_scene_item_ptr_array_t", object)
obs_scene_t = NewType("obs_scene_t", object)
obs_sceneitem_t = NewType("obs_sceneitem_t", object)
obs_service_t = NewType("obs_service_t", object)
obs_source_t = NewType("obs_source_t", object)
obs_view_t = NewType("obs_view_t", object)
obs_volmeter_t = NewType("obs_volmeter_t", object)
obs_weak_canvas_t = NewType("obs_weak_canvas_t", object)
obs_weak_encoder_t = NewType("obs_weak_encoder_t", object)
obs_weak_object_t = NewType("obs_weak_object_t", object)
obs_weak_output_t = NewType("obs_weak_output_t", object)
obs_weak_service_t = NewType("obs_weak_service_t", object)
obs_weak_source_t = NewType("obs_weak_source_t", object)

# Enum constants
# obs_fader_type: Fader types.
OBS_FADER_CUBIC: int = 0
OBS_FADER_IEC: int = 1
OBS_FADER_LOG: int = 2
# obs_peak_meter_type: Peak meter types.
SAMPLE_PEAK_METER: int = 0
TRUE_PEAK_METER: int = 1
OBS_OBU_SEQUENCE_HEADER: int = 1
OBS_OBU_TEMPORAL_DELIMITER: int = 2
OBS_OBU_FRAME_HEADER: int = 3
OBS_OBU_TILE_GROUP: int = 4
OBS_OBU_METADATA: int = 5
OBS_OBU_FRAME: int = 6
OBS_OBU_REDUNDANT_FRAME_HEADER: int = 7
OBS_OBU_TILE_LIST: int = 8
OBS_OBU_PADDING: int = 15
METADATA_TYPE_HDR_CLL: int = 1
METADATA_TYPE_HDR_MDCV: int = 1
METADATA_TYPE_SCALABILITY: int = 2
METADATA_TYPE_ITUT_T35: int = 3
METADATA_TYPE_TIMECODE: int = 4
METADATA_TYPE_USER_PRIVATE_6: int = 5
OBS_NAL_UNKNOWN: int = 0
OBS_NAL_SLICE: int = 1
OBS_NAL_SLICE_DPA: int = 2
OBS_NAL_SLICE_DPB: int = 3
OBS_NAL_SLICE_DPC: int = 4
OBS_NAL_SLICE_IDR: int = 5
OBS_NAL_SEI: int = 6
OBS_NAL_SPS: int = 7
OBS_NAL_PPS: int = 8
OBS_NAL_AUD: int = 9
OBS_NAL_FILLER: int = 12
OBS_DATA_NULL: int = 0
OBS_DATA_STRING: int = 1
OBS_DATA_NUMBER: int = 2
OBS_DATA_BOOLEAN: int = 3
OBS_DATA_OBJECT: int = 4
OBS_DATA_ARRAY: int = 5
OBS_DATA_NUM_INVALID: int = 0
OBS_DATA_NUM_INT: int = 1
OBS_DATA_NUM_DOUBLE: int = 2
OBS_ENCODER_AUDIO: int = 0
OBS_ENCODER_VIDEO: int = 1
OBS_HEVC_NAL_TRAIL_N: int = 0
OBS_HEVC_NAL_TRAIL_R: int = 1
OBS_HEVC_NAL_TSA_N: int = 2
OBS_HEVC_NAL_TSA_R: int = 3
OBS_HEVC_NAL_STSA_N: int = 4
OBS_HEVC_NAL_STSA_R: int = 5
OBS_HEVC_NAL_RADL_N: int = 6
OBS_HEVC_NAL_RADL_R: int = 7
OBS_HEVC_NAL_RASL_N: int = 8
OBS_HEVC_NAL_RASL_R: int = 9
OBS_HEVC_NAL_VCL_N10: int = 10
OBS_HEVC_NAL_VCL_R11: int = 11
OBS_HEVC_NAL_VCL_N12: int = 12
OBS_HEVC_NAL_VCL_R13: int = 13
OBS_HEVC_NAL_VCL_N14: int = 14
OBS_HEVC_NAL_VCL_R15: int = 15
OBS_HEVC_NAL_BLA_W_LP: int = 16
OBS_HEVC_NAL_BLA_W_RADL: int = 17
OBS_HEVC_NAL_BLA_N_LP: int = 18
OBS_HEVC_NAL_IDR_W_RADL: int = 19
OBS_HEVC_NAL_IDR_N_LP: int = 20
OBS_HEVC_NAL_CRA_NUT: int = 21
OBS_HEVC_NAL_RSV_IRAP_VCL22: int = 22
OBS_HEVC_NAL_RSV_IRAP_VCL23: int = 23
OBS_HEVC_NAL_RSV_VCL24: int = 24
OBS_HEVC_NAL_RSV_VCL25: int = 25
OBS_HEVC_NAL_RSV_VCL26: int = 26
OBS_HEVC_NAL_RSV_VCL27: int = 27
OBS_HEVC_NAL_RSV_VCL28: int = 28
OBS_HEVC_NAL_RSV_VCL29: int = 29
OBS_HEVC_NAL_RSV_VCL30: int = 30
OBS_HEVC_NAL_RSV_VCL31: int = 31
OBS_HEVC_NAL_VPS: int = 32
OBS_HEVC_NAL_SPS: int = 33
OBS_HEVC_NAL_PPS: int = 34
OBS_HEVC_NAL_AUD: int = 35
OBS_HEVC_NAL_EOS_NUT: int = 36
OBS_HEVC_NAL_EOB_NUT: int = 37
OBS_HEVC_NAL_FD_NUT: int = 38
OBS_HEVC_NAL_SEI_PREFIX: int = 39
OBS_HEVC_NAL_SEI_SUFFIX: int = 40
OBS_KEY_LAST_VALUE: int = 0
OBS_HOTKEY_REGISTERER_FRONTEND: int = 0
OBS_HOTKEY_REGISTERER_SOURCE: int = 1
OBS_HOTKEY_REGISTERER_OUTPUT: int = 2
OBS_HOTKEY_REGISTERER_ENCODER: int = 3
OBS_HOTKEY_REGISTERER_SERVICE: int = 4
INTERACT_NONE: int = 0
INTERACT_CAPS_KEY: int = 1
INTERACT_SHIFT_KEY: int = 1 << 1
INTERACT_CONTROL_KEY: int = 1 << 2
INTERACT_ALT_KEY: int = 1 << 3
INTERACT_MOUSE_LEFT: int = 1 << 4
INTERACT_MOUSE_MIDDLE: int = 1 << 5
INTERACT_MOUSE_RIGHT: int = 1 << 6
INTERACT_COMMAND_KEY: int = 1 << 7
INTERACT_NUMLOCK_KEY: int = 1 << 8
INTERACT_IS_KEY_PAD: int = 1 << 9
INTERACT_IS_LEFT: int = 1 << 10
INTERACT_IS_RIGHT: int = 1 << 11
MOUSE_LEFT: int = 0
MOUSE_MIDDLE: int = 1
MOUSE_RIGHT: int = 2
INVALID_VIEW: int = 0
MAIN_VIEW: int = 1
AUX_VIEW: int = 2
AUDIO_ACTION_VOL: int = 0
AUDIO_ACTION_MUTE: int = 1
AUDIO_ACTION_PTT: int = 2
AUDIO_ACTION_PTM: int = 3
MEDIA_ACTION_NONE: int = 0
MEDIA_ACTION_PLAY_PAUSE: int = 1
MEDIA_ACTION_RESTART: int = 2
MEDIA_ACTION_STOP: int = 3
MEDIA_ACTION_NEXT: int = 4
MEDIA_ACTION_PREVIOUS: int = 5
MEDIA_ACTION_SET_TIME: int = 6
DELAY_MSG_PACKET: int = 0
DELAY_MSG_START: int = 1
DELAY_MSG_STOP: int = 2
KEYFRAME_TRACK_STATUS_NOT_SEEN: int = 0
KEYFRAME_TRACK_STATUS_SEEN: int = 1
KEYFRAME_TRACK_STATUS_SKIPPED: int = 2
OBS_MISSING_FILE_SOURCE: int = 0
OBS_MISSING_FILE_SCRIPT: int = 1
OBS_NAL_PRIORITY_DISPOSABLE: int = 0
OBS_NAL_PRIORITY_LOW: int = 1
OBS_NAL_PRIORITY_HIGH: int = 2
OBS_NAL_PRIORITY_HIGHEST: int = 3
OBS_NIX_PLATFORM_INVALID: int = 0
OBS_NIX_PLATFORM_X11_EGL: int = 1
OBS_NIX_PLATFORM_WAYLAND: int = 2
OBS_PROPERTY_INVALID: int = 0
OBS_PROPERTY_BOOL: int = 1
OBS_PROPERTY_INT: int = 2
OBS_PROPERTY_FLOAT: int = 3
OBS_PROPERTY_TEXT: int = 4
OBS_PROPERTY_PATH: int = 5
OBS_PROPERTY_LIST: int = 6
OBS_PROPERTY_COLOR: int = 7
OBS_PROPERTY_BUTTON: int = 8
OBS_PROPERTY_FONT: int = 9
OBS_PROPERTY_EDITABLE_LIST: int = 10
OBS_PROPERTY_FRAME_RATE: int = 11
OBS_PROPERTY_GROUP: int = 12
OBS_PROPERTY_COLOR_ALPHA: int = 13
OBS_COMBO_FORMAT_INVALID: int = 0
OBS_COMBO_FORMAT_INT: int = 1
OBS_COMBO_FORMAT_FLOAT: int = 2
OBS_COMBO_FORMAT_STRING: int = 3
OBS_COMBO_FORMAT_BOOL: int = 4
OBS_COMBO_TYPE_INVALID: int = 0
OBS_COMBO_TYPE_EDITABLE: int = 1
OBS_COMBO_TYPE_LIST: int = 2
OBS_COMBO_TYPE_RADIO: int = 3
OBS_EDITABLE_LIST_TYPE_STRINGS: int = 0
OBS_EDITABLE_LIST_TYPE_FILES: int = 1
OBS_EDITABLE_LIST_TYPE_FILES_AND_URLS: int = 2
OBS_PATH_FILE: int = 0
OBS_PATH_FILE_SAVE: int = 1
OBS_PATH_DIRECTORY: int = 2
OBS_TEXT_DEFAULT: int = 0
OBS_TEXT_PASSWORD: int = 1
OBS_TEXT_MULTILINE: int = 2
OBS_TEXT_INFO: int = 3
OBS_TEXT_INFO_NORMAL: int = 0
OBS_TEXT_INFO_WARNING: int = 1
OBS_TEXT_INFO_ERROR: int = 2
OBS_NUMBER_SCROLLER: int = 0
OBS_NUMBER_SLIDER: int = 1
OBS_COMBO_INVALID: int = 0
OBS_GROUP_NORMAL: int = 1
OBS_GROUP_CHECKABLE: int = 2
OBS_BUTTON_DEFAULT: int = 0
OBS_BUTTON_URL: int = 1
OBS_SERVICE_CONNECT_INFO_SERVER_URL: int = 0
OBS_SERVICE_CONNECT_INFO_STREAM_ID: int = 2
OBS_SERVICE_CONNECT_INFO_STREAM_KEY: int = 2
OBS_SERVICE_CONNECT_INFO_USERNAME: int = 4
OBS_SERVICE_CONNECT_INFO_PASSWORD: int = 6
OBS_SERVICE_CONNECT_INFO_ENCRYPT_PASSPHRASE: int = 8
OBS_SERVICE_CONNECT_INFO_BEARER_TOKEN: int = 10
CONVERT_NONE: int = 0
CONVERT_NV12: int = 1
CONVERT_420: int = 2
CONVERT_420_PQ: int = 3
CONVERT_420_A: int = 4
CONVERT_422: int = 5
CONVERT_422P10LE: int = 6
CONVERT_422_A: int = 7
CONVERT_422_PACK: int = 8
CONVERT_444: int = 9
CONVERT_444P12LE: int = 10
CONVERT_444_A: int = 11
CONVERT_444P12LE_A: int = 12
CONVERT_444_A_PACK: int = 13
CONVERT_800: int = 14
CONVERT_RGB_LIMITED: int = 15
CONVERT_BGR3: int = 16
CONVERT_I010: int = 17
CONVERT_P010: int = 18
CONVERT_V210: int = 19
CONVERT_R10L: int = 20
OBS_SOURCE_TYPE_INPUT: int = 0
OBS_SOURCE_TYPE_FILTER: int = 1
OBS_SOURCE_TYPE_TRANSITION: int = 2
OBS_SOURCE_TYPE_SCENE: int = 3
OBS_BALANCE_TYPE_SINE_LAW: int = 0
OBS_BALANCE_TYPE_SQUARE_LAW: int = 1
OBS_BALANCE_TYPE_LINEAR: int = 2
OBS_ICON_TYPE_UNKNOWN: int = 0
OBS_ICON_TYPE_IMAGE: int = 1
OBS_ICON_TYPE_COLOR: int = 2
OBS_ICON_TYPE_SLIDESHOW: int = 3
OBS_ICON_TYPE_AUDIO_INPUT: int = 4
OBS_ICON_TYPE_AUDIO_OUTPUT: int = 5
OBS_ICON_TYPE_DESKTOP_CAPTURE: int = 6
OBS_ICON_TYPE_WINDOW_CAPTURE: int = 7
OBS_ICON_TYPE_GAME_CAPTURE: int = 8
OBS_ICON_TYPE_CAMERA: int = 9
OBS_ICON_TYPE_TEXT: int = 10
OBS_ICON_TYPE_MEDIA: int = 11
OBS_ICON_TYPE_BROWSER: int = 12
OBS_ICON_TYPE_CUSTOM: int = 13
OBS_ICON_TYPE_PROCESS_AUDIO_OUTPUT: int = 14
OBS_MEDIA_STATE_NONE: int = 0
OBS_MEDIA_STATE_PLAYING: int = 1
OBS_MEDIA_STATE_OPENING: int = 2
OBS_MEDIA_STATE_BUFFERING: int = 3
OBS_MEDIA_STATE_PAUSED: int = 4
OBS_MEDIA_STATE_STOPPED: int = 5
OBS_MEDIA_STATE_ENDED: int = 6
OBS_MEDIA_STATE_ERROR: int = 7
OBS_ORDER_MOVE_UP: int = 0
OBS_ORDER_MOVE_DOWN: int = 1
OBS_ORDER_MOVE_TOP: int = 2
OBS_ORDER_MOVE_BOTTOM: int = 3
OBS_NO_DIRECT_RENDERING: int = 0
OBS_ALLOW_DIRECT_RENDERING: int = 1
OBS_SCALE_DISABLE: int = 0
OBS_SCALE_POINT: int = 1
OBS_SCALE_BICUBIC: int = 2
OBS_SCALE_BILINEAR: int = 3
OBS_SCALE_LANCZOS: int = 4
OBS_SCALE_AREA: int = 5
OBS_BLEND_METHOD_DEFAULT: int = 0
OBS_BLEND_METHOD_SRGB_OFF: int = 1
OBS_BLEND_NORMAL: int = 0
OBS_BLEND_ADDITIVE: int = 1
OBS_BLEND_SUBTRACT: int = 2
OBS_BLEND_SCREEN: int = 3
OBS_BLEND_MULTIPLY: int = 4
OBS_BLEND_LIGHTEN: int = 5
OBS_BLEND_DARKEN: int = 6
OBS_BOUNDS_NONE: int = 0
OBS_BOUNDS_STRETCH: int = 1
OBS_BOUNDS_SCALE_INNER: int = 2
OBS_BOUNDS_SCALE_OUTER: int = 3
OBS_BOUNDS_SCALE_TO_WIDTH: int = 4
OBS_BOUNDS_SCALE_TO_HEIGHT: int = 5
OBS_BOUNDS_MAX_ONLY: int = 6
OBS_MODULE_INVALID: int = 0
OBS_MODULE_ENABLED: int = 1
OBS_MODULE_MISSING: int = 2
OBS_MODULE_DISABLED: int = 3
OBS_MODULE_DISABLED_SAFE: int = 4
OBS_MODULE_FAILED_TO_OPEN: int = 5
OBS_MODULE_FAILED_TO_INITIALIZE: int = 6
OBS_EFFECT_DEFAULT: int = 0
OBS_EFFECT_DEFAULT_RECT: int = 1
OBS_EFFECT_OPAQUE: int = 2
OBS_EFFECT_SOLID: int = 3
OBS_EFFECT_BICUBIC: int = 4
OBS_EFFECT_LANCZOS: int = 5
OBS_EFFECT_BILINEAR_LOWRES: int = 6
OBS_EFFECT_PREMULTIPLIED_ALPHA: int = 7
OBS_EFFECT_REPEAT: int = 8
OBS_EFFECT_AREA: int = 9
OBS_OBJ_TYPE_INVALID: int = 0
OBS_OBJ_TYPE_SOURCE: int = 1
OBS_OBJ_TYPE_OUTPUT: int = 2
OBS_OBJ_TYPE_ENCODER: int = 3
OBS_OBJ_TYPE_SERVICE: int = 4
OBS_OBJ_TYPE_CANVAS: int = 5
OBS_TASK_UI: int = 0
OBS_TASK_GRAPHICS: int = 1
OBS_TASK_AUDIO: int = 2
OBS_TASK_DESTROY: int = 3
OBS_DEINTERLACE_MODE_DISABLE: int = 0
OBS_DEINTERLACE_MODE_DISCARD: int = 1
OBS_DEINTERLACE_MODE_RETRO: int = 2
OBS_DEINTERLACE_MODE_BLEND: int = 3
OBS_DEINTERLACE_MODE_BLEND_2X: int = 4
OBS_DEINTERLACE_MODE_LINEAR: int = 5
OBS_DEINTERLACE_MODE_LINEAR_2X: int = 6
OBS_DEINTERLACE_MODE_YADIF: int = 7
OBS_DEINTERLACE_MODE_YADIF_2X: int = 8
OBS_DEINTERLACE_FIELD_ORDER_TOP: int = 0
OBS_DEINTERLACE_FIELD_ORDER_BOTTOM: int = 1
OBS_MONITORING_TYPE_NONE: int = 0
OBS_MONITORING_TYPE_MONITOR_ONLY: int = 1
OBS_MONITORING_TYPE_MONITOR_AND_OUTPUT: int = 2
OBS_TRANSITION_SOURCE_A: int = 0
OBS_TRANSITION_SOURCE_B: int = 1
OBS_TRANSITION_MODE_AUTO: int = 0
OBS_TRANSITION_MODE_MANUAL: int = 1
OBS_TRANSITION_SCALE_MAX_ONLY: int = 0
OBS_TRANSITION_SCALE_ASPECT: int = 1
OBS_TRANSITION_SCALE_STRETCH: int = 2
OBS_SCENE_DUP_REFS: int = 0
OBS_SCENE_DUP_COPY: int = 1
OBS_SCENE_DUP_PRIVATE_REFS: int = 2
OBS_SCENE_DUP_PRIVATE_COPY: int = 3
MAIN: int = 1 << 0
ACTIVATE: int = 1 << 1
MIX_AUDIO: int = 1 << 2
SCENE_REF: int = 1 << 3
EPHEMERAL: int = 1 << 4
PROGRAM: int = ACTIVATE | MIX_AUDIO | SCENE_REF
PREVIEW: int = EPHEMERAL
DEVICE: int = ACTIVATE | EPHEMERAL

def OBSPtr() -> None:
    """No description available."""
    ...

def Replace(valIn: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def OBSRef(val_: Any, arg2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def OBSRefAutoRelease() -> None:
    """No description available."""
    ...

def Get() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def OBSSafeRef(val_: Any, arg2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def OBSSignal() -> None:
    """No description available."""
    ...

def Disconnect() -> None:
    """No description available."""
    ...

def Connect(handler_: Any, signal_: str, callback_: Any, param_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cubic_def_to_db(def_: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def cubic_db_to_def(db: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def iec_def_to_db(def_: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def iec_db_to_def(db: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def log_def_to_db(def_: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def log_db_to_def(db: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def signal_volume_changed(fader: Any, db: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def signal_levels_updated(volmeter: Any, magnitude: Any, peak: Any, input_peak: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def fader_source_volume_changed(vptr: Any, calldata: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def volmeter_source_volume_changed(vptr: Any, calldata: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def fader_source_destroyed(vptr: Any, calldata: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def volmeter_source_destroyed(vptr: Any, calldata: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_nr_channels_from_audio_data(data: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def get_true_peak(previous_samples: Any, samples: Any, nr_samples: int) -> float:  # noqa: ANN401
    """No description available."""
    ...

def get_sample_peak(previous_samples: Any, samples: Any, nr_samples: int) -> float:  # noqa: ANN401
    """No description available."""
    ...

def volmeter_process_peak_last_samples(volmeter: obs_volmeter_t, channel_nr: int, samples: Any, nr_samples: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def volmeter_process_peak(volmeter: obs_volmeter_t, data: Any, nr_channels: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def volmeter_process_magnitude(volmeter: obs_volmeter_t, data: Any, nr_channels: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def volmeter_process_audio_data(volmeter: obs_volmeter_t, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def volmeter_source_data_received(vptr: Any, source: obs_source_t, data: Any, muted: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_fader_create(type: int) -> obs_fader_t:
    """Create a fader."""
    ...

def obs_fader_destroy(fader: obs_fader_t) -> None:
    """Destroy a fader."""
    ...

def obs_fader_set_db(fader: obs_fader_t, db: Any) -> bool:  # noqa: ANN401
    """Set the fader dB value."""
    ...

def obs_fader_get_db(fader: obs_fader_t) -> float:
    """Get the current fader dB value."""
    ...

def obs_fader_set_deflection(fader: obs_fader_t, def_: Any) -> bool:  # noqa: ANN401
    """Set the fader value from deflection."""
    ...

def obs_fader_get_deflection(fader: obs_fader_t) -> float:
    """Get the current fader deflection."""
    ...

def obs_fader_set_mul(fader: obs_fader_t, mul: Any) -> bool:  # noqa: ANN401
    """Set the fader value from multiplier."""
    ...

def obs_fader_get_mul(fader: obs_fader_t) -> float:
    """Get the current fader multiplier value."""
    ...

def obs_fader_attach_source(fader: obs_fader_t, source: obs_source_t) -> bool:
    """Attach the fader to a source."""
    ...

def obs_fader_detach_source(fader: obs_fader_t) -> None:
    """Detach the fader from the currently attached source."""
    ...

def obs_fader_add_callback(fader: obs_fader_t, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_fader_remove_callback(fader: obs_fader_t, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_volmeter_create(type: int) -> obs_volmeter_t:
    """Create a volume meter."""
    ...

def obs_volmeter_destroy(volmeter: obs_volmeter_t) -> None:
    """Destroy a volume meter."""
    ...

def obs_volmeter_attach_source(volmeter: obs_volmeter_t, source: obs_source_t) -> bool:
    """Attach the volume meter to a source."""
    ...

def obs_volmeter_detach_source(volmeter: obs_volmeter_t) -> None:
    """Detach the volume meter from the currently attached source."""
    ...

def obs_volmeter_set_peak_meter_type(volmeter: obs_volmeter_t, peak_meter_type: int) -> None:
    """Set the peak meter type for the volume meter."""
    ...

def obs_volmeter_get_nr_channels(volmeter: obs_volmeter_t) -> int:
    """Get the number of channels which are configured for this source."""
    ...

def obs_volmeter_add_callback(volmeter: obs_volmeter_t, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_volmeter_remove_callback(volmeter: obs_volmeter_t, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_mul_to_db(mul: float) -> float:
    """No description available."""
    ...

def obs_db_to_mul(db: float) -> float:
    """No description available."""
    ...

def obs_fader_db_to_def(fader: obs_fader_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def push_audio_tree(parent: obs_source_t, source: obs_source_t, p: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def is_individual_audio_source(source: obs_source_t) -> bool:
    """No description available."""
    ...

def push_audio_tree2(parent: obs_source_t, source: obs_source_t, p: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def convert_time_to_frames(sample_rate: int, t: int) -> int:
    """No description available."""
    ...

def mix_audio(mixes: Any, source: obs_source_t, channels: int, sample_rate: int, ts: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ignore_audio(source: obs_source_t, channels: int, sample_rate: int, start_ts: int) -> bool:
    """No description available."""
    ...

def discard_if_stopped(source: obs_source_t, channels: int) -> bool:
    """No description available."""
    ...

def discard_audio(audio: Any, source: obs_source_t, channels: int, sample_rate: int, ts: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def audio_buffering_maxed(audio: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_fixed_audio_buffering(audio: Any, sample_rate: int, ts: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def add_audio_buffering(audio: Any, sample_rate: int, ts: Any, min_ts: int, buffering_name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def audio_buffer_insufficient(source: Any, sample_rate: int, min_ts: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def find_min_ts(data: Any, min_ts: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def mark_invalid_sources(data: Any, sample_rate: int, min_ts: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def calc_min_ts(data: Any, sample_rate: int, min_ts: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def release_audio_sources(audio: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def execute_audio_tasks() -> None:
    """No description available."""
    ...

def should_silence_monitored_source(source: obs_source_t, audio: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def clear_audio_output_buf(source: obs_source_t, audio: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def audio_callback(param: Any, start_ts_in: int, end_ts_in: int, out_ts: Any, mixers: int, mixes: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def leb128(buf: Any, size: int, len: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def get_bits(val: int, n: int, count: int) -> int:
    """No description available."""
    ...

def parse_obu_header(buf: Any, size: int, obu_start: Any, obu_size: Any, obu_type: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def encode_uleb128(val: int, out_buf: Any, len_out: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def metadata_obu_itu_t35(itut_t35_buffer: Any, itut_bufsize: int, out_buffer: Any, outbuf_size: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def metadata_obu(source_buffer: Any, source_bufsize: int, out_buffer: Any, outbuf_size: Any, metadata_type: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_av1_keyframe(data: Any, size: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_extract_av1_headers(packet: Any, size: int, new_packet_data: Any, new_packet_size: Any, header_data: Any, header_size: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_avc_keyframe(data: Any, size: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_avc_find_startcode(p: Any, end: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def compute_avc_keyframe_priority(nal_start: Any, is_keyframe: Any, priority: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def serialize_avc_data(s: Any, data: Any, size: int, is_keyframe: Any, priority: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_parse_avc_packet(avc_packet: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_parse_avc_packet_priority(packet: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def has_start_code(data: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_sps_pps(data: Any, size: int, sps: Any, sps_size: Any, pps: Any, pps_size: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_ue_golomb(gb: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def get_sps_high_params(sps: Any, size: int, chroma_format_idc: Any, bit_depth_luma: Any, bit_depth_chroma: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_parse_avc_header(header: Any, data: Any, size: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def obs_extract_avc_headers(packet: Any, size: int, new_packet_data: Any, new_packet_size: Any, header_data: Any, header_size: Any, sei_data: Any, sei_size: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def canvas_dosignal(canvas: obs_canvas_t, signal_obs: str, signal_source: str) -> None:
    """No description available."""
    ...

def canvas_dosignal_source(signal: str, canvas: obs_canvas_t, source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_canvas_release(canvas: obs_canvas_t) -> None:
    """No description available."""
    ...

def obs_weak_canvas_addref(weak: obs_weak_canvas_t) -> None:
    """No description available."""
    ...

def obs_weak_canvas_release(weak: obs_weak_canvas_t) -> None:
    """No description available."""
    ...

def obs_canvas_get_ref(canvas: obs_canvas_t) -> obs_canvas_t:
    """No description available."""
    ...

def obs_canvas_get_weak_canvas(canvas: obs_canvas_t) -> obs_weak_canvas_t:
    """No description available."""
    ...

def obs_weak_canvas_get_canvas(weak: obs_weak_canvas_t) -> obs_canvas_t:
    """No description available."""
    ...

def obs_canvas_create_internal(name: str, uuid: str, ovi: Any, flags: int, private: bool) -> obs_canvas_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_create_main_canvas() -> obs_canvas_t:
    """No description available."""
    ...

def obs_canvas_create(name: str, ovi: Any, flags: int) -> obs_canvas_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_canvas_create_private(name: str, ovi: Any, flags: int) -> obs_canvas_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_canvas_destroy(canvas: obs_canvas_t) -> None:
    """No description available."""
    ...

def obs_save_canvas(source: obs_canvas_t) -> obs_data_t:
    """No description available."""
    ...

def obs_load_canvas(data: obs_data_t) -> obs_canvas_t:
    """No description available."""
    ...

def obs_canvas_clear_mix(canvas: obs_canvas_t) -> None:
    """No description available."""
    ...

def obs_free_canvas_mixes() -> None:
    """No description available."""
    ...

def obs_canvas_has_valid_video_info(canvas: obs_canvas_t) -> bool:
    """No description available."""
    ...

def obs_canvas_reset_video_internal(canvas: obs_canvas_t, ovi: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_canvas_insert_source(canvas: obs_canvas_t, source: obs_source_t) -> None:
    """No description available."""
    ...

def remove_groups_items_cb(scene: obs_scene_t, item: obs_sceneitem_t, param: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def remove_groups_enum_cb(param: Any, scene_source: obs_source_t) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_canvas_remove_source(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_canvas_rename_source(source: obs_source_t, name: str) -> None:
    """No description available."""
    ...

def obs_canvas_reset_video(canvas: obs_canvas_t, ovi: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_canvas_get_video(canvas: obs_canvas_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_canvas_get_video_info(canvas: obs_canvas_t, ovi: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_canvas_get_signal_handler(canvas: obs_canvas_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_canvas_set_channel(canvas: obs_canvas_t, channel: int, source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_canvas_get_channel(canvas: obs_canvas_t, channel: int) -> obs_source_t:
    """No description available."""
    ...

def obs_canvas_scene_create(canvas: obs_canvas_t, name: str) -> obs_scene_t:
    """No description available."""
    ...

def obs_canvas_scene_remove(scene: obs_scene_t) -> None:
    """No description available."""
    ...

def obs_canvas_set_name(canvas: obs_canvas_t, name: str) -> None:
    """No description available."""
    ...

def obs_canvas_get_name(canvas: obs_canvas_t) -> str:
    """No description available."""
    ...

def obs_canvas_get_uuid(canvas: obs_canvas_t) -> str:
    """No description available."""
    ...

def obs_canvas_get_flags(canvas: obs_canvas_t) -> int:
    """No description available."""
    ...

def enum_move_cb(scene: obs_scene_t, item: obs_sceneitem_t, param: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_canvas_move_scene(scene: obs_scene_t, dst: obs_canvas_t) -> None:
    """No description available."""
    ...

def obs_canvas_remove(canvas: obs_canvas_t) -> None:
    """No description available."""
    ...

def obs_canvas_removed(canvas: obs_canvas_t) -> bool:
    """No description available."""
    ...

def obs_canvas_has_video(canvas: obs_canvas_t) -> bool:
    """No description available."""
    ...

def obs_canvas_render(canvas: obs_canvas_t) -> None:
    """No description available."""
    ...

def get_module_extension() -> str:
    """No description available."""
    ...

def add_default_module_paths() -> None:
    """No description available."""
    ...

def find_libobs_data_file(file: str) -> str:
    """No description available."""
    ...

def log_processor_name() -> None:
    """No description available."""
    ...

def log_processor_speed() -> None:
    """No description available."""
    ...

def log_model_name() -> None:
    """No description available."""
    ...

def log_processor_cores() -> None:
    """No description available."""
    ...

def log_emulation_status() -> None:
    """No description available."""
    ...

def log_available_memory() -> None:
    """No description available."""
    ...

def log_os() -> None:
    """No description available."""
    ...

def log_kernel_version() -> None:
    """No description available."""
    ...

def log_system_info() -> None:
    """No description available."""
    ...

def dstr_from_cfstring(str: Any, ref: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_graphics_thread_autorelease(param: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_graphics_thread_loop_autorelease(context: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def hotkeys_retain(platform: obs_hotkeys_platform_t) -> None:
    """No description available."""
    ...

def hotkeys_release(platform: obs_hotkeys_platform_t) -> None:
    """No description available."""
    ...

def obs_key_to_localized_string(key: Any, str: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def key_code_to_string(code: int, str: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def log_layout_name(tis: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def KeyboardEventProc(__unused: Any, type: Any, event: Any, userInfo: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def InputMethodChangedProc(__unused: Any, observer: Any, __unused1: Any, __unused2: Any, __unused3: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkeys_platform_init(hotkeys: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkeys_platform_free(hotkeys: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_key_to_virtual_key(key: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def obs_key_from_virtual_key(keyCode: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkeys_platform_is_pressed(platform: obs_hotkeys_platform_t, key: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def unichar_to_utf8(character: Any, buffer: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_key_combination_to_str(key: Any, str: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_key_to_str(key: Any, str: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_align_size(size: int) -> int:
    """No description available."""
    ...

def get_name_align_size(name: str) -> int:
    """No description available."""
    ...

def get_item_name(item: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def get_data_ptr(item: obs_data_item_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_item_data(item: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_default_data_ptr(item: obs_data_item_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_item_default_data(item: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_autoselect_data_ptr(item: obs_data_item_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_item_autoselect_data(item: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_total_size(item: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def get_item_obj(item: Any) -> obs_data_t:  # noqa: ANN401
    """No description available."""
    ...

def get_item_default_obj(item: Any) -> obs_data_t:  # noqa: ANN401
    """No description available."""
    ...

def get_item_autoselect_obj(item: Any) -> obs_data_t:  # noqa: ANN401
    """No description available."""
    ...

def get_item_array(item: Any) -> obs_data_array_t:  # noqa: ANN401
    """No description available."""
    ...

def get_item_default_array(item: Any) -> obs_data_array_t:  # noqa: ANN401
    """No description available."""
    ...

def get_item_autoselect_array(item: Any) -> obs_data_array_t:  # noqa: ANN401
    """No description available."""
    ...

def item_data_release(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def item_default_data_release(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def item_autoselect_data_release(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def item_data_addref(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def item_default_data_addref(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def item_autoselect_data_addref(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_create(name: str, data: Any, size: int, type: int, default_data: bool, autoselect_data: bool) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_detach(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_reattach(parent: Any, item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_ensure_capacity(item: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_destroy(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def move_data(old_item: obs_data_item_t, old_data: Any, item: obs_data_item_t, data: Any, len: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_setdata(p_item: Any, data: Any, size: int, type: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_default_data(p_item: Any, data: Any, size: int, type: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_autoselect_data(p_item: Any, data: Any, size: int, type: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_add_json_item(data: obs_data_t, key: str, json: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_add_json_object_data(data: obs_data_t, jobj: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_add_json_object(data: obs_data_t, key: str, jobj: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_add_json_array(data: obs_data_t, key: str, jarray: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_add_json_null(data: obs_data_t, key: str) -> None:
    """No description available."""
    ...

def set_json_string(json: Any, name: str, item: obs_data_item_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def set_json_number(json: Any, name: str, item: obs_data_item_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def set_json_bool(json: Any, name: str, item: obs_data_item_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_to_json(data: obs_data_t, with_defaults: bool) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def set_json_obj(json: Any, name: str, item: obs_data_item_t, with_defaults: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def set_json_array(json: Any, name: str, item: obs_data_item_t, with_defaults: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_create() -> obs_data_t:
    """No description available."""
    ...

def obs_data_create_from_json(json_string: str) -> obs_data_t:
    """No description available."""
    ...

def obs_data_create_from_json_file(json_file: str) -> obs_data_t:
    """No description available."""
    ...

def obs_data_create_from_json_file_safe(json_file: str, backup_ext: str) -> obs_data_t:
    """No description available."""
    ...

def obs_data_addref(data: obs_data_t) -> None:
    """No description available."""
    ...

def obs_data_destroy(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_release(data: obs_data_t) -> None:
    """No description available."""
    ...

def obs_data_get_json_internal(data: obs_data_t, pretty: bool, with_defaults: bool) -> str:
    """No description available."""
    ...

def obs_data_get_json(data: obs_data_t) -> str:
    """No description available."""
    ...

def obs_data_get_json_with_defaults(data: obs_data_t) -> str:
    """No description available."""
    ...

def obs_data_get_json_pretty(data: obs_data_t) -> str:
    """No description available."""
    ...

def obs_data_get_json_pretty_with_defaults(data: obs_data_t) -> str:
    """No description available."""
    ...

def obs_data_get_last_json(data: obs_data_t) -> str:
    """No description available."""
    ...

def obs_data_save_json(data: obs_data_t, file: str) -> bool:
    """No description available."""
    ...

def obs_data_save_json_safe(data: obs_data_t, file: str, temp_ext: str, backup_ext: str) -> bool:
    """No description available."""
    ...

def obs_data_save_json_pretty_safe(data: obs_data_t, file: str, temp_ext: str, backup_ext: str) -> bool:
    """No description available."""
    ...

def get_defaults_array_cb(data: obs_data_t, vp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_defaults(data: obs_data_t) -> obs_data_t:
    """No description available."""
    ...

def get_item(data: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def set_item_data(data: Any, item: Any, name: str, ptr: Any, size: int, type: int, default_data: bool, autoselect_data: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def set_item(data: Any, item: Any, name: str, ptr: Any, size: int, type: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def set_item_def(data: Any, item: Any, name: str, ptr: Any, size: int, type: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def set_item_auto(data: Any, item: Any, name: str, ptr: Any, size: int, type: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def copy_obj(data: Any, name: str, obj: Any, callback: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def copy_array(data: Any, name: str, array: Any, callback: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def copy_item(data: Any, item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_apply(target: obs_data_t, apply_data: obs_data_t) -> None:
    """No description available."""
    ...

def obs_data_erase(data: obs_data_t, name: str) -> None:
    """No description available."""
    ...

def clear_item(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_clear(target: obs_data_t) -> None:
    """No description available."""
    ...

def obs_set_string(data: obs_data_t, item: Any, name: str, val: str, set_item_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_set_int(data: obs_data_t, item: Any, name: str, val: int, set_item_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_set_double(data: obs_data_t, item: Any, name: str, val: float, set_item_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_set_bool(data: obs_data_t, item: Any, name: str, val: bool, set_item_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_set_obj(data: obs_data_t, item: Any, name: str, obj: obs_data_t, set_item_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_set_array(data: obs_data_t, item: Any, name: str, array: obs_data_array_t, set_item_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_take_obj(data: obs_data_t, item: Any, name: str, obj: obs_data_t, set_item_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_string(data: obs_data_t, name: str, val: str) -> None:
    """No description available."""
    ...

def obs_data_set_int(data: obs_data_t, name: str, val: int) -> None:
    """No description available."""
    ...

def obs_data_set_double(data: obs_data_t, name: str, val: float) -> None:
    """No description available."""
    ...

def obs_data_set_bool(data: obs_data_t, name: str, val: bool) -> None:
    """No description available."""
    ...

def obs_data_set_obj(data: obs_data_t, name: str, obj: obs_data_t) -> None:
    """No description available."""
    ...

def obs_data_set_array(data: obs_data_t, name: str, array: obs_data_array_t) -> None:
    """No description available."""
    ...

def obs_data_set_default_string(data: obs_data_t, name: str, val: str) -> None:
    """No description available."""
    ...

def obs_data_set_default_int(data: obs_data_t, name: str, val: int) -> None:
    """No description available."""
    ...

def obs_data_set_default_double(data: obs_data_t, name: str, val: float) -> None:
    """No description available."""
    ...

def obs_data_set_default_bool(data: obs_data_t, name: str, val: bool) -> None:
    """No description available."""
    ...

def obs_data_set_default_obj(data: obs_data_t, name: str, obj: obs_data_t) -> None:
    """No description available."""
    ...

def obs_data_set_default_array(data: obs_data_t, name: str, arr: obs_data_array_t) -> None:
    """No description available."""
    ...

def obs_data_set_autoselect_string(data: obs_data_t, name: str, val: str) -> None:
    """No description available."""
    ...

def obs_data_set_autoselect_int(data: obs_data_t, name: str, val: int) -> None:
    """No description available."""
    ...

def obs_data_set_autoselect_double(data: obs_data_t, name: str, val: float) -> None:
    """No description available."""
    ...

def obs_data_set_autoselect_bool(data: obs_data_t, name: str, val: bool) -> None:
    """No description available."""
    ...

def obs_data_set_autoselect_obj(data: obs_data_t, name: str, obj: obs_data_t) -> None:
    """No description available."""
    ...

def obs_data_set_autoselect_array(data: obs_data_t, name: str, arr: obs_data_array_t) -> None:
    """No description available."""
    ...

def obs_data_get_string(data: obs_data_t, name: str) -> str:
    """No description available."""
    ...

def obs_data_get_int(data: obs_data_t, name: str) -> int:
    """No description available."""
    ...

def obs_data_get_double(data: obs_data_t, name: str) -> float:
    """No description available."""
    ...

def obs_data_get_bool(data: obs_data_t, name: str) -> bool:
    """No description available."""
    ...

def obs_data_get_obj(data: obs_data_t, name: str) -> obs_data_t:
    """No description available."""
    ...

def obs_data_get_array(data: obs_data_t, name: str) -> obs_data_array_t:
    """No description available."""
    ...

def obs_data_get_default_string(data: obs_data_t, name: str) -> str:
    """No description available."""
    ...

def obs_data_get_default_int(data: obs_data_t, name: str) -> int:
    """No description available."""
    ...

def obs_data_get_default_double(data: obs_data_t, name: str) -> float:
    """No description available."""
    ...

def obs_data_get_default_bool(data: obs_data_t, name: str) -> bool:
    """No description available."""
    ...

def obs_data_get_default_obj(data: obs_data_t, name: str) -> obs_data_t:
    """No description available."""
    ...

def obs_data_get_default_array(data: obs_data_t, name: str) -> obs_data_array_t:
    """No description available."""
    ...

def obs_data_get_autoselect_string(data: obs_data_t, name: str) -> str:
    """No description available."""
    ...

def obs_data_get_autoselect_int(data: obs_data_t, name: str) -> int:
    """No description available."""
    ...

def obs_data_get_autoselect_double(data: obs_data_t, name: str) -> float:
    """No description available."""
    ...

def obs_data_get_autoselect_bool(data: obs_data_t, name: str) -> bool:
    """No description available."""
    ...

def obs_data_get_autoselect_obj(data: obs_data_t, name: str) -> obs_data_t:
    """No description available."""
    ...

def obs_data_get_autoselect_array(data: obs_data_t, name: str) -> obs_data_array_t:
    """No description available."""
    ...

def obs_data_array_create() -> obs_data_array_t:
    """No description available."""
    ...

def obs_data_array_addref(array: obs_data_array_t) -> None:
    """No description available."""
    ...

def obs_data_array_destroy(array: obs_data_array_t) -> None:
    """No description available."""
    ...

def obs_data_array_release(array: obs_data_array_t) -> None:
    """No description available."""
    ...

def obs_data_array_count(array: obs_data_array_t) -> int:
    """No description available."""
    ...

def obs_data_array_item(array: obs_data_array_t, idx: int) -> obs_data_t:
    """No description available."""
    ...

def obs_data_array_push_back(array: obs_data_array_t, obj: obs_data_t) -> int:
    """No description available."""
    ...

def obs_data_array_insert(array: obs_data_array_t, idx: int, obj: obs_data_t) -> None:
    """No description available."""
    ...

def obs_data_array_push_back_array(array: obs_data_array_t, array2: obs_data_array_t) -> None:
    """No description available."""
    ...

def obs_data_array_erase(array: obs_data_array_t, idx: int) -> None:
    """No description available."""
    ...

def obs_data_array_enum(array: obs_data_array_t, cb: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_has_user_value(data: obs_data_t, name: str) -> bool:
    """No description available."""
    ...

def obs_data_has_default_value(data: obs_data_t, name: str) -> bool:
    """No description available."""
    ...

def obs_data_has_autoselect_value(data: obs_data_t, name: str) -> bool:
    """No description available."""
    ...

def obs_data_item_has_user_value(item: obs_data_item_t) -> bool:
    """No description available."""
    ...

def obs_data_item_has_default_value(item: obs_data_item_t) -> bool:
    """No description available."""
    ...

def obs_data_item_has_autoselect_value(item: obs_data_item_t) -> bool:
    """No description available."""
    ...

def obs_data_unset_user_value(data: obs_data_t, name: str) -> None:
    """No description available."""
    ...

def obs_data_unset_default_value(data: obs_data_t, name: str) -> None:
    """No description available."""
    ...

def obs_data_unset_autoselect_value(data: obs_data_t, name: str) -> None:
    """No description available."""
    ...

def obs_data_item_unset_user_value(item: obs_data_item_t) -> None:
    """No description available."""
    ...

def obs_data_item_unset_default_value(item: obs_data_item_t) -> None:
    """No description available."""
    ...

def obs_data_item_unset_autoselect_value(item: obs_data_item_t) -> None:
    """No description available."""
    ...

def obs_data_first(data: obs_data_t) -> obs_data_item_t:
    """No description available."""
    ...

def obs_data_item_byname(data: obs_data_t, name: str) -> obs_data_item_t:
    """No description available."""
    ...

def obs_data_item_next(item: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_release(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_remove(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_gettype(item: obs_data_item_t) -> int:
    """No description available."""
    ...

def obs_data_item_numtype(item: obs_data_item_t) -> int:
    """No description available."""
    ...

def obs_data_item_get_name(item: obs_data_item_t) -> str:
    """No description available."""
    ...

def obs_data_item_set_string(item: Any, val: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_int(item: Any, val: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_double(item: Any, val: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_bool(item: Any, val: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_obj(item: Any, val: obs_data_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_array(item: Any, val: obs_data_array_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_default_string(item: Any, val: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_default_int(item: Any, val: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_default_double(item: Any, val: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_default_bool(item: Any, val: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_default_obj(item: Any, val: obs_data_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_default_array(item: Any, val: obs_data_array_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_autoselect_string(item: Any, val: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_autoselect_int(item: Any, val: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_autoselect_double(item: Any, val: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_autoselect_bool(item: Any, val: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_autoselect_obj(item: Any, val: obs_data_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_autoselect_array(item: Any, val: obs_data_array_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def item_valid(item: Any, type: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def data_item_get_string(item: obs_data_item_t, get_data: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def item_int(item: Any, get_data: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def data_item_get_int(item: obs_data_item_t, get_data: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def item_double(item: Any, get_data: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def data_item_get_double(item: obs_data_item_t, get_data: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def data_item_get_bool(item: obs_data_item_t, get_data: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def data_item_get_obj(item: obs_data_item_t, get_obj: Any) -> obs_data_t:  # noqa: ANN401
    """No description available."""
    ...

def data_item_get_array(item: obs_data_item_t, get_array: Any) -> obs_data_array_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_get_string(item: obs_data_item_t) -> str:
    """No description available."""
    ...

def obs_data_item_get_int(item: obs_data_item_t) -> int:
    """No description available."""
    ...

def obs_data_item_get_double(item: obs_data_item_t) -> float:
    """No description available."""
    ...

def obs_data_item_get_bool(item: obs_data_item_t) -> bool:
    """No description available."""
    ...

def obs_data_item_get_obj(item: obs_data_item_t) -> obs_data_t:
    """No description available."""
    ...

def obs_data_item_get_array(item: obs_data_item_t) -> obs_data_array_t:
    """No description available."""
    ...

def obs_data_item_get_default_string(item: obs_data_item_t) -> str:
    """No description available."""
    ...

def obs_data_item_get_default_int(item: obs_data_item_t) -> int:
    """No description available."""
    ...

def obs_data_item_get_default_double(item: obs_data_item_t) -> float:
    """No description available."""
    ...

def obs_data_item_get_default_bool(item: obs_data_item_t) -> bool:
    """No description available."""
    ...

def obs_data_item_get_default_obj(item: obs_data_item_t) -> obs_data_t:
    """No description available."""
    ...

def obs_data_item_get_default_array(item: obs_data_item_t) -> obs_data_array_t:
    """No description available."""
    ...

def obs_data_item_get_autoselect_string(item: obs_data_item_t) -> str:
    """No description available."""
    ...

def obs_data_item_get_autoselect_int(item: obs_data_item_t) -> int:
    """No description available."""
    ...

def obs_data_item_get_autoselect_double(item: obs_data_item_t) -> float:
    """No description available."""
    ...

def obs_data_item_get_autoselect_bool(item: obs_data_item_t) -> bool:
    """No description available."""
    ...

def obs_data_item_get_autoselect_obj(item: obs_data_item_t) -> obs_data_t:
    """No description available."""
    ...

def obs_data_item_get_autoselect_array(item: obs_data_item_t) -> obs_data_array_t:
    """No description available."""
    ...

def set_vec2(data: obs_data_t, name: str, val: Any, set_obj: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def set_vec3(data: obs_data_t, name: str, val: Any, set_obj: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def set_vec4(data: obs_data_t, name: str, val: Any, set_obj: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def set_quat(data: obs_data_t, name: str, val: Any, set_obj: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_vec2(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_vec3(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_vec4(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_quat(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_default_vec2(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_default_vec3(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_default_vec4(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_default_quat(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_autoselect_vec2(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_autoselect_vec3(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_autoselect_vec4(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_autoselect_quat(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_vec2(obj: obs_data_t, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_vec3(obj: obs_data_t, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_vec4(obj: obs_data_t, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_quat(obj: obs_data_t, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_vec2(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_vec3(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_vec4(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_quat(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_default_vec2(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_default_vec3(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_default_vec4(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_default_quat(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_autoselect_vec2(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_autoselect_vec3(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_autoselect_vec4(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_autoselect_quat(data: obs_data_t, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def make_frames_per_second(fps: Any, option: str) -> obs_data_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_frames_per_second(data: obs_data_t, name: str, fps: Any, option: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_default_frames_per_second(data: obs_data_t, name: str, fps: Any, option: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_set_autoselect_frames_per_second(data: obs_data_t, name: str, fps: Any, option: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_option(data: obs_data_t, option: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_frames_per_second(data: obs_data_t, fps: Any, option: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_frames_per_second(data: obs_data_t, name: str, fps: Any, option: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_default_frames_per_second(data: obs_data_t, name: str, fps: Any, option: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_get_autoselect_frames_per_second(data: obs_data_t, name: str, fps: Any, option: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_frames_per_second(item: Any, fps: Any, option: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_default_frames_per_second(item: Any, fps: Any, option: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_set_autoselect_frames_per_second(item: Any, fps: Any, option: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_get_frames_per_second(item: obs_data_item_t, fps: Any, option: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_get_default_frames_per_second(item: obs_data_item_t, fps: Any, option: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_item_get_autoselect_frames_per_second(item: obs_data_item_t, fps: Any, option: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_data_newref(data: obs_data_t) -> obs_data_t:
    """No description available."""
    ...

def obs_display_init(display: Any, graphics_data: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_display_create(graphics_data: Any, backround_color: int) -> obs_display_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_display_free(display: obs_display_t) -> None:
    """No description available."""
    ...

def obs_display_destroy(display: obs_display_t) -> None:
    """No description available."""
    ...

def obs_display_resize(display: obs_display_t, cx: int, cy: int) -> None:
    """No description available."""
    ...

def obs_display_update_color_space(display: obs_display_t) -> None:
    """No description available."""
    ...

def obs_display_add_draw_callback(display: obs_display_t, draw: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_display_remove_draw_callback(display: obs_display_t, draw: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def render_display_begin(display: Any, cx: int, cy: int, update_color_space: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def render_display_end() -> None:
    """No description available."""
    ...

def render_display(display: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_display_set_enabled(display: obs_display_t, enable: bool) -> None:
    """No description available."""
    ...

def obs_display_enabled(display: obs_display_t) -> bool:
    """No description available."""
    ...

def obs_display_set_background_color(display: obs_display_t, color: int) -> None:
    """No description available."""
    ...

def obs_display_size(display: obs_display_t, width: Any, height: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def encoder_set_video(encoder: obs_encoder_t, video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def find_encoder(id: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_get_display_name(id: str) -> str:
    """No description available."""
    ...

def obs_encoder_get_module(id: str) -> obs_module_t:
    """No description available."""
    ...

def obs_encoder_load_state(id: str) -> int:
    """No description available."""
    ...

def init_encoder(encoder: Any, name: str, settings: obs_data_t, hotkey_data: obs_data_t) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def create_encoder(id: str, type: int, name: str, settings: obs_data_t, mixer_idx: int, hotkey_data: obs_data_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_video_encoder_create(id: str, name: str, settings: obs_data_t, hotkey_data: obs_data_t) -> obs_encoder_t:
    """No description available."""
    ...

def obs_audio_encoder_create(id: str, name: str, settings: obs_data_t, mixer_idx: int, hotkey_data: obs_data_t) -> obs_encoder_t:
    """No description available."""
    ...

def receive_video(param: Any, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def receive_audio(param: Any, mix_idx: int, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_audio_info(encoder: Any, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_video_info(encoder: Any, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gpu_encode_available(encoder: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def maybe_set_up_gpu_rescale(encoder: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gcd(a: int, b: int) -> int:
    """No description available."""
    ...

def lcm(a: int, b: int) -> int:
    """No description available."""
    ...

def add_connection(encoder: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_group_actually_destroy(group: obs_encoder_group_t) -> None:
    """No description available."""
    ...

def remove_connection(encoder: Any, shutdown: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def free_audio_buffers(encoder: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_destroy(encoder: obs_encoder_t) -> None:
    """No description available."""
    ...

def obs_encoder_get_name(encoder: obs_encoder_t) -> str:
    """No description available."""
    ...

def obs_encoder_set_name(encoder: obs_encoder_t, name: str) -> None:
    """No description available."""
    ...

def get_defaults(info: Any) -> obs_data_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_defaults(id: str) -> obs_data_t:
    """No description available."""
    ...

def obs_encoder_get_defaults(encoder: obs_encoder_t) -> obs_data_t:
    """No description available."""
    ...

def obs_get_encoder_properties(id: str) -> obs_properties_t:
    """No description available."""
    ...

def obs_encoder_properties(encoder: obs_encoder_t) -> obs_properties_t:
    """No description available."""
    ...

def encoder_group_new_reconfigure_request(group: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_update(encoder: obs_encoder_t, settings: obs_data_t) -> None:
    """No description available."""
    ...

def obs_encoder_get_extra_data(encoder: obs_encoder_t, extra_data: Any, size: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_get_settings(encoder: obs_encoder_t) -> obs_data_t:
    """No description available."""
    ...

def reset_audio_buffers(encoder: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def intitialize_audio_encoder(encoder: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_initialize_internal(encoder: obs_encoder_t) -> bool:
    """No description available."""
    ...

def obs_encoder_create_rerouted(encoder: obs_encoder_t, reroute_id: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_initialize(encoder: obs_encoder_t) -> bool:
    """No description available."""
    ...

def maybe_clear_encoder_core_video_mix(encoder: obs_encoder_t) -> None:
    """No description available."""
    ...

def obs_encoder_shutdown(encoder: obs_encoder_t) -> None:
    """No description available."""
    ...

def get_callback_idx(encoder: Any, new_packet: Any, param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def pause_reset(pause: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_start_internal(encoder: obs_encoder_t, new_packet: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_start(encoder: obs_encoder_t, new_packet: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_stop(encoder: obs_encoder_t, new_packet: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_get_codec(encoder: obs_encoder_t) -> str:
    """No description available."""
    ...

def obs_get_encoder_codec(id: str) -> str:
    """No description available."""
    ...

def obs_encoder_get_type(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_get_encoder_type(id: str) -> int:
    """No description available."""
    ...

def obs_encoder_get_encoded_frames(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_set_scaled_size(encoder: obs_encoder_t, width: int, height: int) -> None:
    """No description available."""
    ...

def obs_encoder_set_gpu_scale_type(encoder: obs_encoder_t, gpu_scale_type: int) -> None:
    """No description available."""
    ...

def obs_encoder_set_frame_rate_divisor(encoder: obs_encoder_t, divisor: int) -> bool:
    """No description available."""
    ...

def obs_encoder_scaling_enabled(encoder: obs_encoder_t) -> bool:
    """No description available."""
    ...

def obs_encoder_get_width(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_get_height(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_gpu_scaling_enabled(encoder: obs_encoder_t) -> bool:
    """No description available."""
    ...

def obs_encoder_get_scale_type(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_get_frame_rate_divisor(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_get_sample_rate(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_get_frame_size(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_get_mixer_index(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_set_video(encoder: obs_encoder_t, video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_set_audio(encoder: obs_encoder_t, audio: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_video(encoder: obs_encoder_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_parent_video(encoder: obs_encoder_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_audio(encoder: obs_encoder_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_active(encoder: obs_encoder_t) -> bool:
    """No description available."""
    ...

def get_sei(encoder: Any, sei: Any, size: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def send_first_video_packet(encoder: Any, cb: Any, packet: Any, packet_time: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def send_packet(encoder: Any, cb: Any, packet: Any, packet_time: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def full_stop(encoder: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def send_off_encoder_packet(encoder: obs_encoder_t, success: bool, received: bool, pkt: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def do_encode(encoder: Any, frame: Any, frame_cts: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def video_pause_check_internal(pause: Any, ts: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def video_pause_check(pause: Any, timestamp: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def handle_encoder_group_reconfigure_request(encoder: obs_encoder_t) -> None:
    """No description available."""
    ...

def clear_audio(encoder: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def push_back_audio(encoder: Any, data: Any, size: int, offset_size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calc_offset_size(encoder: Any, v_start_ts: int, a_start_ts: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def start_from_buffer(encoder: Any, v_start_ts: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def buffer_audio(encoder: Any, data: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def send_audio_data(encoder: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def pause_audio(pause: Any, data: Any, sample_rate: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def unpause_audio(pause: Any, data: Any, sample_rate: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def audio_pause_check_internal(pause: Any, data: Any, sample_rate: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def audio_pause_check(pause: Any, data: Any, sample_rate: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_add_output(encoder: Any, output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_remove_output(encoder: Any, output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_packet_create_instance(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_packet_ref(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_packet_release(pkt: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_set_preferred_video_format(encoder: obs_encoder_t, format: int) -> None:
    """No description available."""
    ...

def obs_encoder_get_preferred_video_format(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_set_preferred_color_space(encoder: obs_encoder_t, colorspace: int) -> None:
    """No description available."""
    ...

def obs_encoder_get_preferred_color_space(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_set_preferred_range(encoder: obs_encoder_t, range: int) -> None:
    """No description available."""
    ...

def obs_encoder_get_preferred_range(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_release(encoder: obs_encoder_t) -> None:
    """No description available."""
    ...

def obs_weak_encoder_addref(weak: obs_weak_encoder_t) -> None:
    """No description available."""
    ...

def obs_weak_encoder_release(weak: obs_weak_encoder_t) -> None:
    """No description available."""
    ...

def obs_encoder_get_ref(encoder: obs_encoder_t) -> obs_encoder_t:
    """No description available."""
    ...

def obs_encoder_get_weak_encoder(encoder: obs_encoder_t) -> obs_weak_encoder_t:
    """No description available."""
    ...

def obs_weak_encoder_get_encoder(weak: obs_weak_encoder_t) -> obs_encoder_t:
    """No description available."""
    ...

def obs_weak_encoder_references_encoder(weak: obs_weak_encoder_t, encoder: obs_encoder_t) -> bool:
    """No description available."""
    ...

def obs_encoder_get_type_data(encoder: obs_encoder_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_get_id(encoder: obs_encoder_t) -> str:
    """No description available."""
    ...

def obs_get_encoder_caps(encoder_id: str) -> int:
    """No description available."""
    ...

def obs_encoder_get_caps(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_paused(output: obs_encoder_t) -> bool:
    """No description available."""
    ...

def obs_encoder_get_last_error(encoder: obs_encoder_t) -> str:
    """No description available."""
    ...

def obs_encoder_set_last_error(encoder: obs_encoder_t, message: str) -> None:
    """No description available."""
    ...

def obs_encoder_get_pause_offset(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_has_roi(encoder: obs_encoder_t) -> bool:
    """No description available."""
    ...

def obs_encoder_add_roi(encoder: obs_encoder_t, roi: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_clear_roi(encoder: obs_encoder_t) -> None:
    """No description available."""
    ...

def obs_encoder_enum_roi(encoder: obs_encoder_t, enum_proc: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_get_roi_increment(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_encoder_set_group(encoder: obs_encoder_t, group: obs_encoder_group_t) -> bool:
    """No description available."""
    ...

def obs_encoder_group_create() -> obs_encoder_group_t:
    """No description available."""
    ...

def obs_encoder_group_destroy(group: obs_encoder_group_t) -> None:
    """No description available."""
    ...

def obs_encoder_video_tex_active(encoder: obs_encoder_t, format: int) -> bool:
    """No description available."""
    ...

def obs_encoder_get_priming_samples(encoder: obs_encoder_t) -> int:
    """No description available."""
    ...

def obs_register_encoder_s(info: Any, size: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_hevc_keyframe(data: Any, size: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def compute_hevc_keyframe_priority(nal_start: Any, is_keyframe: Any, priority: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def serialize_hevc_data(s: Any, data: Any, size: int, is_keyframe: Any, priority: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_parse_hevc_packet(hevc_packet: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_parse_hevc_packet_priority(packet: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def obs_extract_hevc_headers(packet: Any, size: int, new_packet_data: Any, new_packet_size: Any, header_data: Any, header_size: Any, sei_data: Any, sei_size: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_name_map_insert(hmap: Any, key: str, v: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_name_map_lookup(hmap: obs_hotkey_name_map_item_t, key: str, v: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_key_to_name(key: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def obs_key_from_name_fallback(name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def init_name_map() -> None:
    """No description available."""
    ...

def obs_key_from_name(name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_name_map_free() -> None:
    """No description available."""
    ...

def lock() -> bool:
    """No description available."""
    ...

def unlock() -> None:
    """No description available."""
    ...

def obs_hotkey_get_id(key: obs_hotkey_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_get_name(key: obs_hotkey_t) -> str:
    """No description available."""
    ...

def obs_hotkey_get_description(key: obs_hotkey_t) -> str:
    """No description available."""
    ...

def obs_hotkey_get_registerer_type(key: obs_hotkey_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_get_registerer(key: obs_hotkey_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_get_pair_partner_id(key: obs_hotkey_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_binding_get_key_combination(binding: obs_hotkey_binding_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_binding_get_hotkey_id(binding: obs_hotkey_binding_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_binding_get_hotkey(binding: obs_hotkey_binding_t) -> obs_hotkey_t:
    """No description available."""
    ...

def obs_hotkey_set_name(id: Any, name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_set_description(id: Any, desc: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_pair_set_names(id: Any, name0: str, name1: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_pair_set_descriptions(id: Any, desc0: str, desc1: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def hotkey_signal(signal: str, hotkey: obs_hotkey_t) -> None:
    """No description available."""
    ...

def load_bindings(hotkey: obs_hotkey_t, data: obs_data_array_t) -> None:
    """No description available."""
    ...

def context_add_hotkey(context: Any, id: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_register_internal(type: Any, registerer: Any, context: Any, name: str, description: str, func: Any, data: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def create_hotkey_pair(context: Any, func0: Any, func1: Any, data0: Any, data1: Any) -> obs_hotkey_pair_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_pair_first_func(data: Any, id: Any, hotkey: obs_hotkey_t, pressed: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_pair_second_func(data: Any, id: Any, hotkey: obs_hotkey_t, pressed: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def register_hotkey_pair_internal(type: Any, registerer: Any, weak_ref: Any, context: Any, name0: str, description0: str, name1: str, description1: str, func0: Any, func1: Any, data0: Any, data1: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_id_(id_: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def weak_encoder_ref(ref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def weak_output_ref(ref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def weak_service_ref(ref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def weak_source_ref(ref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def enum_bindings(func: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def enum_context_hotkeys(context: Any, func: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def load_modifier(modifiers: Any, data: obs_data_t, name: str, flag: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def create_binding(hotkey: obs_hotkey_t, combo: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def load_binding(hotkey: obs_hotkey_t, data: obs_data_t) -> None:
    """No description available."""
    ...

def remove_bindings(id: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_load_bindings(id: Any, combinations: obs_key_combination_t, num: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_load(id: Any, data: obs_data_array_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def enum_load_bindings(data: Any, hotkey: obs_hotkey_t) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkeys_load_encoder(encoder: obs_encoder_t, hotkeys: obs_data_t) -> None:
    """No description available."""
    ...

def obs_hotkeys_load_output(output: obs_output_t, hotkeys: obs_data_t) -> None:
    """No description available."""
    ...

def obs_hotkeys_load_service(service: obs_service_t, hotkeys: obs_data_t) -> None:
    """No description available."""
    ...

def obs_hotkeys_load_source(source: obs_source_t, hotkeys: obs_data_t) -> None:
    """No description available."""
    ...

def obs_hotkey_pair_load(id: Any, data0: obs_data_array_t, data1: obs_data_array_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def save_modifier(modifiers: int, data: obs_data_t, name: str, flag: int) -> None:
    """No description available."""
    ...

def save_bindings_helper(data: Any, idx: int, binding: obs_hotkey_binding_t) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def save_hotkey(hotkey: obs_hotkey_t) -> obs_data_array_t:
    """No description available."""
    ...

def obs_hotkey_save(id: Any) -> obs_data_array_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_pair_save(id: Any, p_data0: Any, p_data1: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def enum_save_hotkey(data: Any, hotkey: obs_hotkey_t) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def save_context_hotkeys(context: Any) -> obs_data_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkeys_save_encoder(encoder: obs_encoder_t) -> obs_data_t:
    """No description available."""
    ...

def obs_hotkeys_save_output(output: obs_output_t) -> obs_data_t:
    """No description available."""
    ...

def obs_hotkeys_save_service(service: obs_service_t) -> obs_data_t:
    """No description available."""
    ...

def obs_hotkeys_save_source(source: obs_source_t) -> obs_data_t:
    """No description available."""
    ...

def binding_finder(data: Any, idx: int, binding: obs_hotkey_binding_t) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def find_binding(id: Any, idx: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def release_pressed_binding(binding: obs_hotkey_binding_t) -> None:
    """No description available."""
    ...

def release_registerer(hotkey: obs_hotkey_t) -> None:
    """No description available."""
    ...

def unregister_hotkey(id: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def unregister_hotkey_pair(id: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_unregister(id: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_pair_unregister(id: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def context_release_hotkeys(context: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def context_release_hotkey_pairs(context: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkeys_context_release(context: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkeys_free() -> None:
    """No description available."""
    ...

def obs_enum_hotkeys(func: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_hotkey_bindings(func: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def modifiers_match(binding: obs_hotkey_binding_t, modifiers_: int, strict_modifiers: bool) -> bool:
    """No description available."""
    ...

def is_pressed(key: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def press_released_binding(binding: obs_hotkey_binding_t) -> None:
    """No description available."""
    ...

def handle_binding(binding: obs_hotkey_binding_t, modifiers: int, no_press: bool, strict_modifiers: bool, pressed: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def inject_hotkey(data: Any, idx: int, binding: obs_hotkey_binding_t) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_inject_event(hotkey: Any, pressed: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_enable_background_press(enable: bool) -> None:
    """No description available."""
    ...

def query_hotkey(data: Any, idx: int, binding: obs_hotkey_binding_t) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def query_hotkeys() -> None:
    """No description available."""
    ...

def obs_hotkey_thread(arg: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_trigger_routed_callback(id: Any, pressed: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_set_callback_routing_func(func: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_enable_callback_rerouting(enable: bool) -> None:
    """No description available."""
    ...

def obs_set_key_translation(key: Any, translation: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkeys_set_translations_s(translations: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_hotkey_translation(key: Any, def_: str) -> str:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkey_update_atomic(func: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_hotkeys_set_audio_hotkeys_translations(mute: str, unmute: str, push_to_mute: str, push_to_talk: str) -> None:
    """No description available."""
    ...

def obs_hotkeys_set_sceneitem_hotkeys_translations(show: str, hide: str) -> None:
    """No description available."""
    ...

def obs_key_combination_is_empty(combo: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def packet_dts_usec(packet: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def obs_object_valid(obj: Any, f: str, t: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def free_module(mod: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def free_module_path(omp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def free_module_metadata(omi: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def check_path(data: str, path: str, output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_view_init(view: Any, type: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_view_free(view: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_create_video_mix(ovi: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_free_video_mix(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def add_ready_encoder_group(encoder: obs_encoder_t) -> None:
    """No description available."""
    ...

def DARRAY(arg1: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_graphics_thread(param: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_graphics_thread_loop(context: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_load_effect(effect: Any, file: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_mix_for_video(video: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def start_raw_video(video: Any, conversion: Any, frame_rate_divisor: int, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def stop_raw_video(video: Any, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_context_data_init(context: Any, type: int, settings: obs_data_t, name: str, uuid: str, hotkey_data: obs_data_t, private: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_context_init_control(context: Any, object: Any, destroy: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_context_data_free(context: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_context_data_insert(context: Any, mutex: Any, first: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_context_data_insert_name(context: Any, mutex: Any, first: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_context_data_insert_uuid(context: Any, mutex: Any, first_uuid: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_context_data_remove(context: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_context_data_remove_name(context: Any, mutex: Any, phead: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_context_data_remove_uuid(context: Any, mutex: Any, puuid_head: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_context_wait(context: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_context_data_setname(context: Any, name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_context_data_setname_ht(context: Any, name: str, phead: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_ref_addref(ref: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_ref_release(ref: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_weak_ref_addref(ref: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_weak_ref_release(ref: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_weak_ref_get_ref(ref: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_weak_ref_expired(ref: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_source_info(id: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_source_info2(unversioned_id: str, ver: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_init_context(source: Any, settings: obs_data_t, name: str, uuid: str, hotkey_data: obs_data_t, private: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_transition_init(transition: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_transition_free(transition: obs_source_t) -> None:
    """No description available."""
    ...

def obs_transition_tick(transition: obs_source_t, t: float) -> None:
    """No description available."""
    ...

def obs_transition_enum_sources(transition: obs_source_t, enum_callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_transition_save(source: obs_source_t, data: obs_data_t) -> None:
    """No description available."""
    ...

def obs_transition_load(source: obs_source_t, data: obs_data_t) -> None:
    """No description available."""
    ...

def audio_monitor_create(source: obs_source_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def audio_monitor_reset(monitor: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def audio_monitor_destroy(monitor: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_create_canvas(canvas: obs_canvas_t, id: str, name: str, settings: obs_data_t, hotkey_data: obs_data_t) -> obs_source_t:
    """No description available."""
    ...

def obs_source_create_set_last_ver(canvas: obs_canvas_t, id: str, name: str, uuid: str, settings: obs_data_t, hotkey_data: obs_data_t, last_obs_ver: int, is_private: bool) -> obs_source_t:
    """No description available."""
    ...

def obs_source_destroy(source: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_addref(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_dosignal(source: Any, signal_obs: str, signal_source: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_dosignal_canvas(source: Any, canvas: Any, signal_obs: str, signal_source: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def frame_out_of_bounds(source: obs_source_t, ts: int) -> bool:
    """No description available."""
    ...

def convert_video_format(format: int, trc: int) -> int:
    """No description available."""
    ...

def convert_video_space(format: int, trc: int) -> int:
    """No description available."""
    ...

def obs_source_set_texcoords_centered(source: obs_source_t, centered: bool) -> None:
    """No description available."""
    ...

def obs_source_activate(source: obs_source_t, type: int) -> None:
    """No description available."""
    ...

def obs_source_deactivate(source: obs_source_t, type: int) -> None:
    """No description available."""
    ...

def obs_source_video_tick(source: obs_source_t, seconds: float) -> None:
    """No description available."""
    ...

def obs_source_get_target_volume(source: obs_source_t, target: obs_source_t) -> float:
    """No description available."""
    ...

def obs_source_get_last_async_ts(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_audio_render(source: obs_source_t, mixers: int, channels: int, sample_rate: int, size: int) -> None:
    """No description available."""
    ...

def add_alignment(v: Any, align: int, cx: int, cy: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def filter_async_video(source: obs_source_t, in_: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def update_async_texture(source: Any, frame: Any, tex: Any, texrender: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def update_async_textures(source: Any, frame: Any, tex: Any, texrender: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_async_texture_size(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def remove_async_frame(source: obs_source_t, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def set_deinterlace_texture_size(source: obs_source_t) -> None:
    """No description available."""
    ...

def deinterlace_process_last_frame(source: obs_source_t, sys_time: int) -> None:
    """No description available."""
    ...

def deinterlace_update_async_video(source: obs_source_t) -> None:
    """No description available."""
    ...

def deinterlace_render(s: obs_source_t) -> None:
    """No description available."""
    ...

def do_output_signal(output: Any, signal: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def process_delay(data: Any, packet: Any, packet_time: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_cleanup_delay(output: obs_output_t) -> None:
    """No description available."""
    ...

def obs_output_delay_start(output: obs_output_t) -> bool:
    """No description available."""
    ...

def obs_output_delay_stop(output: obs_output_t) -> None:
    """No description available."""
    ...

def obs_output_actual_start(output: obs_output_t) -> bool:
    """No description available."""
    ...

def obs_output_actual_stop(output: obs_output_t, force: bool, ts: int) -> None:
    """No description available."""
    ...

def find_output(id: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_remove_encoder(output: Any, encoder: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_destroy(output: obs_output_t) -> None:
    """No description available."""
    ...

def start_gpu_encode(encoder: obs_encoder_t) -> bool:
    """No description available."""
    ...

def stop_gpu_encode(encoder: obs_encoder_t) -> None:
    """No description available."""
    ...

def find_service(id: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_activate(service: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_deactivate(service: Any, remove: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_initialize(service: Any, output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_destroy(service: obs_service_t) -> None:
    """No description available."""
    ...

def obs_output_remove_encoder_internal(output: Any, encoder: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def source_profiler_frame_begin() -> None:
    """No description available."""
    ...

def source_profiler_frame_collect() -> None:
    """No description available."""
    ...

def source_profiler_render_begin() -> None:
    """No description available."""
    ...

def source_profiler_render_end() -> None:
    """No description available."""
    ...

def source_profiler_reset_video(ovi: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def source_profiler_async_frame_received(source: obs_source_t) -> None:
    """No description available."""
    ...

def source_profiler_source_tick_start() -> int:
    """No description available."""
    ...

def source_profiler_source_tick_end(source: obs_source_t, start: int) -> None:
    """No description available."""
    ...

def source_profiler_source_render_begin(timer: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def source_profiler_source_render_end(source: obs_source_t, start: int, timer: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def source_profiler_remove_source(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_missing_files_create() -> obs_missing_files_t:
    """No description available."""
    ...

def obs_missing_files_destroy(files: obs_missing_files_t) -> None:
    """No description available."""
    ...

def obs_missing_files_add_file(files: obs_missing_files_t, file: obs_missing_file_t) -> None:
    """No description available."""
    ...

def obs_missing_files_count(files: obs_missing_files_t) -> int:
    """No description available."""
    ...

def obs_missing_files_get_file(files: obs_missing_files_t, idx: int) -> obs_missing_file_t:
    """No description available."""
    ...

def obs_missing_files_append(dst: obs_missing_files_t, src: obs_missing_files_t) -> None:
    """No description available."""
    ...

def obs_missing_file_create(path: str, callback: Any, src_type: int, src: Any, data: Any) -> obs_missing_file_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_missing_file_release(file: obs_missing_file_t) -> None:
    """No description available."""
    ...

def obs_missing_file_destroy(file: obs_missing_file_t) -> None:
    """No description available."""
    ...

def obs_missing_file_issue_callback(file: obs_missing_file_t, new_path: str) -> None:
    """No description available."""
    ...

def obs_missing_file_get_path(file: obs_missing_file_t) -> str:
    """No description available."""
    ...

def obs_missing_file_get_source_name(file: obs_missing_file_t) -> str:
    """No description available."""
    ...

def req_func_not_found(name: str, path: str) -> int:
    """No description available."""
    ...

def load_module_exports(mod: Any, path: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def obs_module_get_locale_string(mod: obs_module_t, lookup_string: str, translated_string: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_module_get_locale_text(mod: obs_module_t, text: str) -> str:
    """No description available."""
    ...

def get_module_name(file: str) -> str:
    """No description available."""
    ...

def obs_module_load_metadata(mod: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def obs_open_module(module: Any, path: str, data_path: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def obs_create_disabled_module(module: Any, path: str, data_path: str, state: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_init_module(module: obs_module_t) -> bool:
    """No description available."""
    ...

def obs_log_loaded_modules() -> None:
    """No description available."""
    ...

def obs_get_module_file_name(module: obs_module_t) -> str:
    """No description available."""
    ...

def obs_get_module_name(module: obs_module_t) -> str:
    """No description available."""
    ...

def obs_get_module_author(module: obs_module_t) -> str:
    """No description available."""
    ...

def obs_get_module_description(module: obs_module_t) -> str:
    """No description available."""
    ...

def obs_get_module_binary_path(module: obs_module_t) -> str:
    """No description available."""
    ...

def obs_get_module_data_path(module: obs_module_t) -> str:
    """No description available."""
    ...

def obs_get_module_id(module: obs_module_t) -> str:
    """No description available."""
    ...

def obs_get_module_version(module: obs_module_t) -> str:
    """No description available."""
    ...

def obs_module_add_source(module: obs_module_t, id: str) -> None:
    """No description available."""
    ...

def obs_module_add_output(module: obs_module_t, id: str) -> None:
    """No description available."""
    ...

def obs_module_add_encoder(module: obs_module_t, id: str) -> None:
    """No description available."""
    ...

def obs_module_add_service(module: obs_module_t, id: str) -> None:
    """No description available."""
    ...

def obs_get_module(name: str) -> obs_module_t:
    """No description available."""
    ...

def obs_get_disabled_module(name: str) -> obs_module_t:
    """No description available."""
    ...

def obs_get_module_lib(module: obs_module_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_find_module_file(module: obs_module_t, file: str) -> str:
    """No description available."""
    ...

def obs_module_get_config_path(module: obs_module_t, file: str) -> str:
    """No description available."""
    ...

def obs_add_module_path(bin: str, data: str) -> None:
    """No description available."""
    ...

def obs_add_safe_module(name: str) -> None:
    """No description available."""
    ...

def obs_add_core_module(name: str) -> None:
    """No description available."""
    ...

def obs_add_disabled_module(name: str) -> None:
    """No description available."""
    ...

def get_plugin_info(path: str, is_obs_plugin: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def is_safe_module(name: str) -> bool:
    """No description available."""
    ...

def is_core_module(name: str) -> bool:
    """No description available."""
    ...

def is_disabled_module(name: str) -> bool:
    """No description available."""
    ...

def obs_get_module_allow_disable(name: str) -> bool:
    """No description available."""
    ...

def load_all_callback(param: Any, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_load_all_modules() -> None:
    """No description available."""
    ...

def obs_load_all_modules2(mfi: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_module_failure_info_free(mfi: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_post_load_modules() -> None:
    """No description available."""
    ...

def make_data_dir(parsed_data_dir: Any, data_dir: str, name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def make_data_directory(module_name: str, data_dir: str) -> str:
    """No description available."""
    ...

def parse_binary_from_directory(parsed_bin_path: Any, bin_path: str, file: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def process_found_module(omp: Any, path: str, directory: bool, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def find_modules_in_path(omp: Any, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_find_modules2(callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_find_modules(callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_modules(callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_module_load_locale(module: obs_module_t, default_locale: str, locale: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_register_output_s(info: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_register_service_s(info: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_module_load() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_module_unload() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_module_post_load() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_module_set_locale(locale: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_module_free_locale() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_module_text(lookup_string: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_module_get_string(lookup_string: str, translated_string: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_current_module() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_module_name() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_module_description() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ff_avc_find_startcode_internal(p: Any, end: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_nal_find_startcode(p: Any, end: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_set_nix_platform(platform: int) -> None:
    """No description available."""
    ...

def obs_get_nix_platform() -> int:
    """No description available."""
    ...

def obs_set_nix_platform_display(display: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_nix_platform_display() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_wayland_key_from_virtual_key(sym: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def load_keymap_data(keymap: Any, key: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def rebuild_keymap_data(plat: obs_hotkeys_platform_t) -> None:
    """No description available."""
    ...

def platform_keyboard_keymap(data: Any, keyboard: Any, format: int, fd: int, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def platform_keyboard_modifiers(data: Any, keyboard: Any, serial: int, mods_depressed: int, mods_latched: int, mods_locked: int, group: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def platform_keyboard_key(data: Any, keyboard: Any, serial: int, time: int, key: int, state: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def platform_keyboard_enter(data: Any, keyboard: Any, serial: int, surface: Any, keys: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def platform_keyboard_leave(data: Any, keyboard: Any, serial: int, surface: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def platform_keyboard_repeat_info(data: Any, keyboard: Any, rate: int, delay: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def platform_seat_capabilities(data: Any, seat: Any, capabilities: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def platform_seat_name(data: Any, seat: Any, name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def platform_registry_handler(data: Any, registry: Any, id: int, interface: str, version: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def platform_registry_remover(data: Any, registry: Any, id: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_wayland_log_info() -> None:
    """No description available."""
    ...

def obs_nix_wayland_hotkeys_platform_init(hotkeys: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_wayland_hotkeys_platform_free(hotkeys: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_wayland_hotkeys_platform_is_pressed(context: obs_hotkeys_platform_t, key: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_wayland_key_to_str(key: Any, dstr: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_wayland_key_to_virtual_key(key: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_wayland_get_hotkeys_vtable() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_x11_log_info() -> None:
    """No description available."""
    ...

def get_keysym(key: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def fill_base_keysyms(hotkeys: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def key_from_base_keysym(context: obs_hotkeys_platform_t, code: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def add_key(context: obs_hotkeys_platform_t, key: Any, code: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def fill_keycodes(hotkeys: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def default_screen(context: obs_hotkeys_platform_t, connection: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def root_window(context: obs_hotkeys_platform_t, connection: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_x11_hotkeys_platform_init(hotkeys: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_x11_hotkeys_platform_free(hotkeys: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def mouse_button_pressed(connection: Any, context: obs_hotkeys_platform_t, key: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def keycode_pressed(reply: Any, code: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def key_pressed(connection: Any, context: obs_hotkeys_platform_t, key: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_x11_hotkeys_platform_is_pressed(context: obs_hotkeys_platform_t, key: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_key_translation(dstr: Any, keycode: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_x11_key_to_str(key: Any, dstr: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def key_from_keycode(context: obs_hotkeys_platform_t, code: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_x11_key_from_virtual_key(sym: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_x11_key_to_virtual_key(key: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def obs_nix_x11_get_hotkeys_vtable() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def log_memory_info() -> None:
    """No description available."""
    ...

def add_combo_key(key: Any, str: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def delay_active(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def delay_capturing(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def flag_encoded(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def log_flag_encoded(output: Any, func_name: str, inverse_log: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def push_packet(output: Any, packet: Any, packet_time: Any, t: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def process_delay_data(output: Any, dd: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def pop_packet(output: Any, t: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_set_delay(output: obs_output_t, delay_sec: int, flags: int) -> None:
    """No description available."""
    ...

def obs_output_get_delay(output: obs_output_t) -> int:
    """No description available."""
    ...

def obs_output_get_active_delay(output: obs_output_t) -> int:
    """No description available."""
    ...

def active(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def reconnecting(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def stopping(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def data_capture_ending(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def flag_video(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def log_flag_video(output: Any, func_name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def flag_audio(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def log_flag_audio(output: Any, func_name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def flag_service(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def log_flag_service(output: Any, func_name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_get_display_name(id: str) -> str:
    """No description available."""
    ...

def obs_output_get_module(id: str) -> obs_module_t:
    """No description available."""
    ...

def obs_output_load_state(id: str) -> int:
    """No description available."""
    ...

def init_output_handlers(output: Any, name: str, settings: obs_data_t, hotkey_data: obs_data_t) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_create(id: str, name: str, settings: obs_data_t, hotkey_data: obs_data_t) -> obs_output_t:
    """No description available."""
    ...

def free_packets(output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def clear_raw_audio_buffers(output: obs_output_t) -> None:
    """No description available."""
    ...

def destroy_caption_track(ctrack_ptr: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_get_name(output: obs_output_t) -> str:
    """No description available."""
    ...

def obs_output_start(output: obs_output_t) -> bool:
    """No description available."""
    ...

def data_active(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def log_frame_info(output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def signal_stop(output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_stop(output: obs_output_t) -> None:
    """No description available."""
    ...

def obs_output_force_stop(output: obs_output_t) -> None:
    """No description available."""
    ...

def obs_output_active(output: obs_output_t) -> bool:
    """No description available."""
    ...

def obs_output_get_flags(output: obs_output_t) -> int:
    """No description available."""
    ...

def obs_get_output_flags(id: str) -> int:
    """No description available."""
    ...

def obs_output_defaults(id: str) -> obs_data_t:
    """No description available."""
    ...

def obs_get_output_properties(id: str) -> obs_properties_t:
    """No description available."""
    ...

def obs_output_properties(output: obs_output_t) -> obs_properties_t:
    """No description available."""
    ...

def obs_output_update(output: obs_output_t, settings: obs_data_t) -> None:
    """No description available."""
    ...

def obs_output_get_settings(output: obs_output_t) -> obs_data_t:
    """No description available."""
    ...

def obs_output_can_pause(output: obs_output_t) -> bool:
    """No description available."""
    ...

def end_pause(pause: Any, ts: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_closest_v_ts(pause: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def pause_can_start(pause: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def pause_can_stop(pause: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_first_audio_encoder_index(output: Any, index: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_first_video_encoder_index(output: Any, index: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoded_output_pause(output: obs_output_t, pause: bool) -> bool:
    """No description available."""
    ...

def obs_raw_output_pause(output: obs_output_t, pause: bool) -> bool:
    """No description available."""
    ...

def obs_output_pause(output: obs_output_t, pause: bool) -> bool:
    """No description available."""
    ...

def obs_output_paused(output: obs_output_t) -> bool:
    """No description available."""
    ...

def obs_output_get_pause_offset(output: obs_output_t) -> int:
    """No description available."""
    ...

def obs_output_get_signal_handler(output: obs_output_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_get_proc_handler(output: obs_output_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_set_media(output: obs_output_t, video: Any, audio: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_audio(output: obs_output_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_first_mixer(output: obs_output_t) -> int:
    """No description available."""
    ...

def obs_output_set_mixer(output: obs_output_t, mixer_idx: int) -> None:
    """No description available."""
    ...

def obs_output_get_mixer(output: obs_output_t) -> int:
    """No description available."""
    ...

def obs_output_set_mixers(output: obs_output_t, mixers: int) -> None:
    """No description available."""
    ...

def obs_output_get_mixers(output: obs_output_t) -> int:
    """No description available."""
    ...

def create_caption_track() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_set_video_encoder2(output: obs_output_t, encoder: obs_encoder_t, idx: int) -> None:
    """No description available."""
    ...

def obs_output_set_video_encoder(output: obs_output_t, encoder: obs_encoder_t) -> None:
    """No description available."""
    ...

def obs_output_set_audio_encoder(output: obs_output_t, encoder: obs_encoder_t, idx: int) -> None:
    """No description available."""
    ...

def obs_output_get_video_encoder2(output: obs_output_t, idx: int) -> obs_encoder_t:
    """No description available."""
    ...

def obs_output_get_video_encoder(output: obs_output_t) -> obs_encoder_t:
    """No description available."""
    ...

def obs_output_get_audio_encoder(output: obs_output_t, idx: int) -> obs_encoder_t:
    """No description available."""
    ...

def obs_output_set_service(output: obs_output_t, service: obs_service_t) -> None:
    """No description available."""
    ...

def obs_output_get_service(output: obs_output_t) -> obs_service_t:
    """No description available."""
    ...

def obs_output_set_reconnect_settings(output: obs_output_t, retry_count: int, retry_sec: int) -> None:
    """No description available."""
    ...

def obs_output_get_total_bytes(output: obs_output_t) -> int:
    """No description available."""
    ...

def obs_output_get_frames_dropped(output: obs_output_t) -> int:
    """No description available."""
    ...

def obs_output_get_total_frames(output: obs_output_t) -> int:
    """No description available."""
    ...

def obs_output_set_preferred_size2(output: obs_output_t, width: int, height: int, idx: int) -> None:
    """No description available."""
    ...

def obs_output_set_preferred_size(output: obs_output_t, width: int, height: int) -> None:
    """No description available."""
    ...

def obs_output_get_width2(output: obs_output_t, idx: int) -> int:
    """No description available."""
    ...

def obs_output_get_width(output: obs_output_t) -> int:
    """No description available."""
    ...

def obs_output_get_height2(output: obs_output_t, idx: int) -> int:
    """No description available."""
    ...

def obs_output_get_height(output: obs_output_t) -> int:
    """No description available."""
    ...

def obs_output_set_video_conversion(output: obs_output_t, conversion: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_set_audio_conversion(output: obs_output_t, conversion: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_valid(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def audio_valid(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def can_begin_data_capture(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def has_scaling(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_get_video_conversion(output: obs_output_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_audio_conversion(output: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_encoder_index(output: Any, pkt: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def check_received(output: Any, out: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def apply_interleaved_packet_offset(output: Any, out: Any, packet_time: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def has_higher_opposing_ts(output: Any, packet: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def extract_buffer_from_sei(sei: Any, data_out: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def add_caption(output: Any, out: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def send_interleaved(output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def set_higher_ts(output: Any, packet: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def find_first_packet_type(output: Any, type: int, audio_idx: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def find_first_packet_type_idx(output: Any, type: int, audio_idx: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def get_interleaved_start_idx(output: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def get_encoder_duration(encoder: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def prune_premature_packets(output: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def discard_to_idx(output: Any, idx: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def prune_interleaved_packets(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def find_last_packet_type_idx(output: Any, type: int, idx: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def find_last_packet_type(output: Any, type: int, audio_idx: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_audio_and_video_packets(output: Any, video: Any, audio: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def initialize_interleaved_packets(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def insert_interleaved_packet(output: Any, out: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def resort_interleaved_packets(output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def discard_unused_audio_packets(output: Any, dts_usec: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def purge_encoder_group_keyframe_data(output: obs_output_t, idx: int) -> bool:
    """No description available."""
    ...

def check_encoder_group_keyframe_alignment(output: obs_output_t, packet: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def apply_ept_offsets(output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def count_streamable_frames(output: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def interleave_packets(data: Any, packet: Any, packet_time: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def default_encoded_callback(param: Any, packet: Any, packet_time: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def default_raw_video_callback(param: Any, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def prepare_audio(output: Any, old: Any, new: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def default_raw_audio_callback(param: Any, mix_idx: int, in_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def start_audio_encoders(output: Any, encoded_callback: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def start_video_encoders(output: Any, encoded_callback: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def start_raw_audio(output: obs_output_t) -> None:
    """No description available."""
    ...

def reset_packet_data(output: obs_output_t) -> None:
    """No description available."""
    ...

def preserve_active(output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def hook_data_capture(output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def signal_start(output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def signal_reconnect(output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def signal_reconnect_success(output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_can_begin_data_capture(output: obs_output_t, flags: int) -> bool:
    """No description available."""
    ...

def initialize_audio_encoders(output: obs_output_t) -> bool:
    """No description available."""
    ...

def initialize_video_encoders(output: obs_output_t) -> bool:
    """No description available."""
    ...

def pair_encoders(output: obs_output_t) -> None:
    """No description available."""
    ...

def obs_output_initialize_encoders(output: obs_output_t, flags: int) -> bool:
    """No description available."""
    ...

def begin_delayed_capture(output: obs_output_t) -> bool:
    """No description available."""
    ...

def reset_raw_output(output: obs_output_t) -> None:
    """No description available."""
    ...

def calculate_batch_size(output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_begin_data_capture(output: obs_output_t, flags: int) -> bool:
    """No description available."""
    ...

def stop_audio_encoders(output: obs_output_t, encoded_callback: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def stop_video_encoders(output: obs_output_t, encoded_callback: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def stop_raw_audio(output: obs_output_t) -> None:
    """No description available."""
    ...

def end_data_capture_thread(data: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_end_data_capture_internal(output: obs_output_t, signal: bool) -> None:
    """No description available."""
    ...

def obs_output_end_data_capture(output: obs_output_t) -> None:
    """No description available."""
    ...

def reconnect_thread(param: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def output_reconnect(output: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def check_reconnect_cb(output: obs_output_t, code: int) -> bool:
    """No description available."""
    ...

def can_reconnect(output: obs_output_t, code: int) -> bool:
    """No description available."""
    ...

def obs_output_signal_stop(output: obs_output_t, code: int) -> None:
    """No description available."""
    ...

def obs_output_release(output: obs_output_t) -> None:
    """No description available."""
    ...

def obs_weak_output_addref(weak: obs_weak_output_t) -> None:
    """No description available."""
    ...

def obs_weak_output_release(weak: obs_weak_output_t) -> None:
    """No description available."""
    ...

def obs_output_get_ref(output: obs_output_t) -> obs_output_t:
    """No description available."""
    ...

def obs_output_get_weak_output(output: obs_output_t) -> obs_weak_output_t:
    """No description available."""
    ...

def obs_weak_output_get_output(weak: obs_weak_output_t) -> obs_output_t:
    """No description available."""
    ...

def obs_weak_output_references_output(weak: obs_weak_output_t, output: obs_output_t) -> bool:
    """No description available."""
    ...

def obs_output_get_type_data(output: obs_output_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_get_id(output: obs_output_t) -> str:
    """No description available."""
    ...

def obs_output_caption(output: obs_output_t, captions: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def caption_text_new(text: str, bytes: int, tail: Any, head: Any, display_duration: float) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_output_caption_text1(output: obs_output_t, text: str) -> None:
    """No description available."""
    ...

def obs_output_output_caption_text2(output: obs_output_t, text: str, display_duration: float) -> None:
    """No description available."""
    ...

def obs_output_get_congestion(output: obs_output_t) -> float:
    """No description available."""
    ...

def obs_output_get_connect_time_ms(output: obs_output_t) -> int:
    """No description available."""
    ...

def obs_output_get_last_error(output: obs_output_t) -> str:
    """No description available."""
    ...

def obs_output_set_last_error(output: obs_output_t, message: str) -> None:
    """No description available."""
    ...

def obs_output_reconnecting(output: obs_output_t) -> bool:
    """No description available."""
    ...

def obs_output_get_supported_video_codecs(output: obs_output_t) -> str:
    """No description available."""
    ...

def obs_output_get_supported_audio_codecs(output: obs_output_t) -> str:
    """No description available."""
    ...

def obs_output_get_protocols(output: obs_output_t) -> str:
    """No description available."""
    ...

def obs_enum_output_types_with_protocol(protocol: str, data: Any, enum_cb: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_output_supported_video_codecs(id: str) -> str:
    """No description available."""
    ...

def obs_get_output_supported_audio_codecs(id: str) -> str:
    """No description available."""
    ...

def obs_output_add_packet_callback(output: obs_output_t, packet_cb: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_remove_packet_callback(output: obs_output_t, packet_cb: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_set_reconnect_callback(output: obs_output_t, reconnect_cb: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_property_data(prop: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def path_data_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def editable_list_data_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def list_item_free(data: Any, item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def list_data_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def frame_rate_data_options_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def frame_rate_data_ranges_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def frame_rate_data_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def group_data_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def int_data_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def float_data_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def button_data_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_properties_create() -> obs_properties_t:
    """No description available."""
    ...

def obs_properties_set_param(props: obs_properties_t, param: Any, destroy: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_properties_set_flags(props: obs_properties_t, flags: int) -> None:
    """No description available."""
    ...

def obs_properties_get_flags(props: obs_properties_t) -> int:
    """No description available."""
    ...

def obs_properties_get_param(props: obs_properties_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_properties_create_param(param: Any, destroy: Any) -> obs_properties_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_property_destroy(property: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_properties_destroy(props: obs_properties_t) -> None:
    """No description available."""
    ...

def obs_properties_first(props: obs_properties_t) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_get(props: obs_properties_t, name: str) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_get_parent(props: obs_properties_t) -> obs_properties_t:
    """No description available."""
    ...

def obs_properties_remove_by_name(props: obs_properties_t, property: str) -> None:
    """No description available."""
    ...

def obs_properties_apply_settings(props: obs_properties_t, settings: obs_data_t) -> None:
    """No description available."""
    ...

def get_property_size(type: int) -> int:
    """No description available."""
    ...

def new_prop(props: Any, name: str, desc: str, type: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_topmost_parent(props: obs_properties_t) -> obs_properties_t:
    """No description available."""
    ...

def contains_prop(props: Any, name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def has_prop(props: Any, name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_type_data(prop: Any, type: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_properties_add_bool(props: obs_properties_t, name: str, desc: str) -> obs_property_t:
    """No description available."""
    ...

def add_int(props: obs_properties_t, name: str, desc: str, min: int, max: int, step: int, type: int) -> obs_property_t:
    """No description available."""
    ...

def add_flt(props: obs_properties_t, name: str, desc: str, min: float, max: float, step: float, type: int) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_add_int(props: obs_properties_t, name: str, desc: str, min: int, max: int, step: int) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_add_float(props: obs_properties_t, name: str, desc: str, min: float, max: float, step: float) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_add_int_slider(props: obs_properties_t, name: str, desc: str, min: int, max: int, step: int) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_add_float_slider(props: obs_properties_t, name: str, desc: str, min: float, max: float, step: float) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_add_text(props: obs_properties_t, name: str, desc: str, type: int) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_add_path(props: obs_properties_t, name: str, description: str, type: int, filter: str, default_path: str) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_add_list(props: obs_properties_t, name: str, desc: str, type: int, format: int) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_add_color(props: obs_properties_t, name: str, desc: str) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_add_color_alpha(props: obs_properties_t, name: str, desc: str) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_add_button2(props: obs_properties_t, name: str, text: str, callback: Any, priv: Any) -> obs_property_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_properties_add_font(props: obs_properties_t, name: str, description: str) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_add_editable_list(props: obs_properties_t, name: str, desc: str, type: int, filter: str, default_path: str) -> obs_property_t:
    """No description available."""
    ...

def obs_properties_add_frame_rate(props: obs_properties_t, name: str, desc: str) -> obs_property_t:
    """No description available."""
    ...

def check_property_group_recursion(parent: obs_properties_t, group: obs_properties_t) -> bool:
    """No description available."""
    ...

def check_property_group_duplicates(parent: obs_properties_t, group: obs_properties_t) -> bool:
    """No description available."""
    ...

def obs_properties_add_group(props: obs_properties_t, name: str, desc: str, type: int, group: obs_properties_t) -> obs_property_t:
    """No description available."""
    ...

def is_combo(p: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_list_data(p: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_list_fmt_data(p: Any, format: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_property_next(p: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_property_set_modified_callback2(p: obs_property_t, modified2: Any, priv: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_property_modified(p: obs_property_t, settings: obs_data_t) -> bool:
    """No description available."""
    ...

def obs_property_button_clicked(p: obs_property_t, obj: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_property_set_visible(p: obs_property_t, visible: bool) -> None:
    """No description available."""
    ...

def obs_property_set_enabled(p: obs_property_t, enabled: bool) -> None:
    """No description available."""
    ...

def obs_property_set_description(p: obs_property_t, description: str) -> None:
    """No description available."""
    ...

def obs_property_set_long_description(p: obs_property_t, long_desc: str) -> None:
    """No description available."""
    ...

def obs_property_name(p: obs_property_t) -> str:
    """No description available."""
    ...

def obs_property_description(p: obs_property_t) -> str:
    """No description available."""
    ...

def obs_property_long_description(p: obs_property_t) -> str:
    """No description available."""
    ...

def obs_property_get_type(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_enabled(p: obs_property_t) -> bool:
    """No description available."""
    ...

def obs_property_visible(p: obs_property_t) -> bool:
    """No description available."""
    ...

def obs_property_int_min(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_int_max(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_int_step(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_int_type(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_int_suffix(p: obs_property_t) -> str:
    """No description available."""
    ...

def obs_property_float_min(p: obs_property_t) -> float:
    """No description available."""
    ...

def obs_property_float_max(p: obs_property_t) -> float:
    """No description available."""
    ...

def obs_property_float_step(p: obs_property_t) -> float:
    """No description available."""
    ...

def obs_property_float_suffix(p: obs_property_t) -> str:
    """No description available."""
    ...

def obs_property_float_type(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_text_type(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_text_monospace(p: obs_property_t) -> bool:
    """No description available."""
    ...

def obs_property_text_info_type(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_text_info_word_wrap(p: obs_property_t) -> bool:
    """No description available."""
    ...

def obs_property_path_type(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_path_filter(p: obs_property_t) -> str:
    """No description available."""
    ...

def obs_property_path_default_path(p: obs_property_t) -> str:
    """No description available."""
    ...

def obs_property_list_type(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_list_format(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_int_set_limits(p: obs_property_t, min: int, max: int, step: int) -> None:
    """No description available."""
    ...

def obs_property_float_set_limits(p: obs_property_t, min: float, max: float, step: float) -> None:
    """No description available."""
    ...

def obs_property_int_set_suffix(p: obs_property_t, suffix: str) -> None:
    """No description available."""
    ...

def obs_property_float_set_suffix(p: obs_property_t, suffix: str) -> None:
    """No description available."""
    ...

def obs_property_text_set_monospace(p: obs_property_t, monospace: bool) -> None:
    """No description available."""
    ...

def obs_property_text_set_info_type(p: obs_property_t, type: int) -> None:
    """No description available."""
    ...

def obs_property_text_set_info_word_wrap(p: obs_property_t, word_wrap: bool) -> None:
    """No description available."""
    ...

def obs_property_button_set_type(p: obs_property_t, type: int) -> None:
    """No description available."""
    ...

def obs_property_button_set_url(p: obs_property_t, url: str) -> None:
    """No description available."""
    ...

def obs_property_list_clear(p: obs_property_t) -> None:
    """No description available."""
    ...

def add_item(data: Any, name: str, val: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def insert_item(data: Any, idx: int, name: str, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_property_list_add_string(p: obs_property_t, name: str, val: str) -> int:
    """No description available."""
    ...

def obs_property_list_add_int(p: obs_property_t, name: str, val: int) -> int:
    """No description available."""
    ...

def obs_property_list_add_float(p: obs_property_t, name: str, val: float) -> int:
    """No description available."""
    ...

def obs_property_list_add_bool(p: obs_property_t, name: str, val: bool) -> int:
    """No description available."""
    ...

def obs_property_list_insert_string(p: obs_property_t, idx: int, name: str, val: str) -> None:
    """No description available."""
    ...

def obs_property_list_insert_int(p: obs_property_t, idx: int, name: str, val: int) -> None:
    """No description available."""
    ...

def obs_property_list_insert_float(p: obs_property_t, idx: int, name: str, val: float) -> None:
    """No description available."""
    ...

def obs_property_list_insert_bool(p: obs_property_t, idx: int, name: str, val: bool) -> None:
    """No description available."""
    ...

def obs_property_list_item_remove(p: obs_property_t, idx: int) -> None:
    """No description available."""
    ...

def obs_property_list_item_count(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_list_item_disabled(p: obs_property_t, idx: int) -> bool:
    """No description available."""
    ...

def obs_property_list_item_disable(p: obs_property_t, idx: int, disabled: bool) -> None:
    """No description available."""
    ...

def obs_property_list_item_name(p: obs_property_t, idx: int) -> str:
    """No description available."""
    ...

def obs_property_list_item_string(p: obs_property_t, idx: int) -> str:
    """No description available."""
    ...

def obs_property_list_item_int(p: obs_property_t, idx: int) -> int:
    """No description available."""
    ...

def obs_property_list_item_float(p: obs_property_t, idx: int) -> float:
    """No description available."""
    ...

def obs_property_list_item_bool(p: obs_property_t, idx: int) -> bool:
    """No description available."""
    ...

def obs_property_editable_list_type(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_editable_list_filter(p: obs_property_t) -> str:
    """No description available."""
    ...

def obs_property_editable_list_default_path(p: obs_property_t) -> str:
    """No description available."""
    ...

def obs_property_frame_rate_clear(p: obs_property_t) -> None:
    """No description available."""
    ...

def obs_property_frame_rate_options_clear(p: obs_property_t) -> None:
    """No description available."""
    ...

def obs_property_frame_rate_fps_ranges_clear(p: obs_property_t) -> None:
    """No description available."""
    ...

def obs_property_frame_rate_option_add(p: obs_property_t, name: str, description: str) -> int:
    """No description available."""
    ...

def obs_property_frame_rate_fps_range_add(p: obs_property_t, min: Any, max: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def obs_property_frame_rate_option_insert(p: obs_property_t, idx: int, name: str, description: str) -> None:
    """No description available."""
    ...

def obs_property_frame_rate_fps_range_insert(p: obs_property_t, idx: int, min: Any, max: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_property_frame_rate_options_count(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_frame_rate_option_name(p: obs_property_t, idx: int) -> str:
    """No description available."""
    ...

def obs_property_frame_rate_option_description(p: obs_property_t, idx: int) -> str:
    """No description available."""
    ...

def obs_property_frame_rate_fps_ranges_count(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_frame_rate_fps_range_min(p: obs_property_t, idx: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_property_frame_rate_fps_range_max(p: obs_property_t, idx: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_property_group_type(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_group_content(p: obs_property_t) -> obs_properties_t:
    """No description available."""
    ...

def obs_property_button_type(p: obs_property_t) -> int:
    """No description available."""
    ...

def obs_property_button_url(p: obs_property_t) -> str:
    """No description available."""
    ...

def resize_group(group: obs_sceneitem_t, scene_resize: bool) -> None:
    """No description available."""
    ...

def resize_scene(scene: obs_scene_t) -> None:
    """No description available."""
    ...

def signal_parent(parent: obs_scene_t, name: str, params: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_ungrouped_transform(group: obs_sceneitem_t, item: obs_sceneitem_t, pos: Any, scale: Any, rot: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def crop_enabled(crop: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def item_texture_enabled(item: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def init_hotkeys(scene: obs_scene_t, item: obs_sceneitem_t, name: str) -> None:
    """No description available."""
    ...

def signal_item_remove(parent: Any, item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def scene_getname(unused: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def group_getname(unused: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def scene_create(settings: obs_data_t, source: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def full_lock(scene: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def full_unlock(scene: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_remove_internal(item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def remove_all_items(scene: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def scene_destroy(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def transition_active(transition: obs_source_t) -> bool:
    """No description available."""
    ...

def scene_enum_sources(data: Any, enum_callback: Any, param: Any, active: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def scene_enum_active_sources(data: Any, enum_callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def scene_enum_all_sources(data: Any, enum_callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def detach_sceneitem(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def attach_sceneitem(parent: Any, item: Any, prev: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def scene_getwidth(data: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def scene_getheight(data: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def canvas_getwidth(weak: obs_weak_canvas_t) -> int:
    """No description available."""
    ...

def canvas_getheight(weak: obs_weak_canvas_t) -> int:
    """No description available."""
    ...

def get_scene_dimensions(item: obs_sceneitem_t, x: Any, y: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def nudge_abs_values(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def pos_from_absolute(dst: Any, v: Any, item: obs_sceneitem_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def pos_to_absolute(dst: Any, v: Any, item: obs_sceneitem_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def size_from_absolute(dst: Any, v: Any, item: obs_sceneitem_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def size_to_absolute(dst: Any, v: Any, item: obs_sceneitem_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def item_canvas_scale(dst: Any, item: obs_sceneitem_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def item_relative_scale(dst: Any, v: Any, item: obs_sceneitem_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def crop_to_bounds(item: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def calculate_bounds_data(item: Any, origin: Any, scale: Any, cx: Any, cy: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calc_cx(item: Any, width: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def calc_cy(item: Any, height: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def update_nested_scene_crop(item: Any, width: int, height: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def update_item_transform(item: Any, update_tex: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def source_size_changed(item: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def scale_filter_enabled(item: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def default_blending_enabled(item: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def item_is_scene(item: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def render_item_texture(item: Any, current_space: int, source_space: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def are_texcoords_centered(m: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def render_item(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def scene_video_tick(data: Any, seconds: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def update_transforms_and_prune_sources(scene: obs_scene_t, remove_items: obs_scene_item_ptr_array_t, group_sceneitem: obs_sceneitem_t, scene_size_changed: bool) -> None:
    """No description available."""
    ...

def scene_size_changed(scene: obs_scene_t) -> bool:
    """No description available."""
    ...

def scene_video_render(data: Any, effect: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def set_visibility(item: Any, vis: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_scene_add_internal(scene: obs_scene_t, source: obs_source_t, insert_after: obs_sceneitem_t, id: int) -> obs_sceneitem_t:
    """No description available."""
    ...

def scene_load_item(scene: Any, item_data: obs_data_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def scene_load(data: Any, settings: obs_data_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def scene_save(data: Any, settings: obs_data_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def scene_save_item(array: obs_data_array_t, item: Any, backup_group: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def apply_scene_item_audio_actions(item: Any, buf: Any, ts: int, sample_rate: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def apply_scene_item_volume(item: Any, buf: Any, ts: int, sample_rate: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def process_all_audio_actions(item: Any, sample_rate: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def mix_audio_with_buf(p_out: Any, p_in: Any, buf_in: Any, pos: int, count: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def scene_audio_render(data: Any, ts_out: Any, audio_output: Any, mixers: int, channels: int, sample_rate: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def scene_video_get_color_space(data: Any, count: int, preferred_spaces: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def create_id(canvas: obs_canvas_t, id: str, name: str) -> obs_scene_t:
    """No description available."""
    ...

def create_private_id(id: str, name: str) -> obs_scene_t:
    """No description available."""
    ...

def obs_scene_create(name: str) -> obs_scene_t:
    """No description available."""
    ...

def obs_scene_create_private(name: str) -> obs_scene_t:
    """No description available."""
    ...

def get_child_at_idx(scene: obs_scene_t, idx: int) -> obs_source_t:
    """No description available."""
    ...

def dup_child(old_items: obs_scene_item_ptr_array_t, idx: int, new_scene: obs_scene_t, private: bool) -> obs_source_t:
    """No description available."""
    ...

def new_ref(source: obs_source_t) -> obs_source_t:
    """No description available."""
    ...

def duplicate_item_data(dst: Any, src: Any, defer_texture_update: bool, duplicate_hotkeys: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_scene_duplicate(scene: obs_scene_t, name: str, type: int) -> obs_scene_t:
    """No description available."""
    ...

def obs_scene_addref(scene: obs_scene_t) -> None:
    """No description available."""
    ...

def obs_scene_get_ref(scene: obs_scene_t) -> obs_scene_t:
    """No description available."""
    ...

def obs_scene_release(scene: obs_scene_t) -> None:
    """No description available."""
    ...

def obs_scene_get_source(scene: obs_scene_t) -> obs_source_t:
    """No description available."""
    ...

def obs_scene_from_source(source: obs_source_t) -> obs_scene_t:
    """No description available."""
    ...

def obs_group_from_source(source: obs_source_t) -> obs_scene_t:
    """No description available."""
    ...

def obs_scene_find_source(scene: obs_scene_t, name: str) -> obs_sceneitem_t:
    """No description available."""
    ...

def obs_scene_find_source_recursive(scene: obs_scene_t, name: str) -> obs_sceneitem_t:
    """No description available."""
    ...

def obs_scene_find_sceneitem_by_id(scene: obs_scene_t, id: int) -> obs_sceneitem_t:
    """No description available."""
    ...

def obs_scene_enum_items(scene: obs_scene_t, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def sceneitem_get_ref(si: obs_sceneitem_t) -> obs_sceneitem_t:
    """No description available."""
    ...

def hotkey_show_sceneitem(data: Any, id: Any, hotkey: obs_hotkey_t, pressed: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def hotkey_hide_sceneitem(data: Any, id: Any, hotkey: obs_hotkey_t, pressed: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def sceneitem_rename_hotkey(scene_item: obs_sceneitem_t, new_name: str) -> None:
    """No description available."""
    ...

def sceneitem_renamed(param: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def source_has_audio(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_scene_add(scene: obs_scene_t, source: obs_source_t) -> obs_sceneitem_t:
    """No description available."""
    ...

def obs_sceneitem_destroy(item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_addref(item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_release(item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_remove(item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_save(item: obs_sceneitem_t, arr: obs_data_array_t) -> None:
    """No description available."""
    ...

def sceneitem_restore(data: obs_data_t, vp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitems_add(scene: obs_scene_t, data: obs_data_array_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_get_scene(item: obs_sceneitem_t) -> obs_scene_t:
    """No description available."""
    ...

def obs_sceneitem_get_source(item: obs_sceneitem_t) -> obs_source_t:
    """No description available."""
    ...

def save_transform_states(scene: obs_scene_t, item: obs_sceneitem_t, vp_pass: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_scene_save_transform_states(scene: obs_scene_t, all_items: bool) -> obs_data_t:
    """No description available."""
    ...

def load_transform_states(temp: obs_data_t, vp_scene: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def iterate_scenes_and_groups_transform_states(data: obs_data_t, vp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_scene_load_transform_states(state: str) -> None:
    """No description available."""
    ...

def obs_sceneitem_select(item: obs_sceneitem_t, select: bool) -> None:
    """No description available."""
    ...

def obs_sceneitem_selected(item: obs_sceneitem_t) -> bool:
    """No description available."""
    ...

def obs_sceneitem_set_pos(item: obs_sceneitem_t, pos: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_set_rot(item: obs_sceneitem_t, rot: float) -> None:
    """No description available."""
    ...

def obs_sceneitem_set_scale(item: obs_sceneitem_t, scale: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_set_alignment(item: obs_sceneitem_t, alignment: int) -> None:
    """No description available."""
    ...

def signal_reorder(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def signal_refresh(scene: obs_scene_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_set_order(item: obs_sceneitem_t, movement: int) -> None:
    """No description available."""
    ...

def obs_sceneitem_get_order_position(item: obs_sceneitem_t) -> int:
    """No description available."""
    ...

def obs_sceneitem_set_order_position(item: obs_sceneitem_t, position: int) -> None:
    """No description available."""
    ...

def obs_sceneitem_set_bounds_type(item: obs_sceneitem_t, type: int) -> None:
    """No description available."""
    ...

def obs_sceneitem_set_bounds_alignment(item: obs_sceneitem_t, alignment: int) -> None:
    """No description available."""
    ...

def obs_sceneitem_set_bounds_crop(item: obs_sceneitem_t, crop: bool) -> None:
    """No description available."""
    ...

def obs_sceneitem_set_bounds(item: obs_sceneitem_t, bounds: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_get_pos(item: obs_sceneitem_t, pos: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_get_rot(item: obs_sceneitem_t) -> float:
    """No description available."""
    ...

def obs_sceneitem_get_scale(item: obs_sceneitem_t, scale: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_get_alignment(item: obs_sceneitem_t) -> int:
    """No description available."""
    ...

def obs_sceneitem_get_bounds_type(item: obs_sceneitem_t) -> int:
    """No description available."""
    ...

def obs_sceneitem_get_bounds_alignment(item: obs_sceneitem_t) -> int:
    """No description available."""
    ...

def obs_sceneitem_get_bounds_crop(item: obs_sceneitem_t) -> bool:
    """No description available."""
    ...

def obs_sceneitem_get_bounds(item: obs_sceneitem_t, bounds: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def scene_item_get_info_internal(item: obs_sceneitem_t, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_get_info2(item: obs_sceneitem_t, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def scene_item_set_info_internal(item: obs_sceneitem_t, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_set_info2(item: obs_sceneitem_t, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_get_draw_transform(item: obs_sceneitem_t, transform: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_get_box_transform(item: obs_sceneitem_t, transform: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_get_box_scale(item: obs_sceneitem_t, scale: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_visible(item: obs_sceneitem_t) -> bool:
    """No description available."""
    ...

def group_item_transition(scene: obs_scene_t, item: obs_sceneitem_t, param: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_set_visible(item: obs_sceneitem_t, visible: bool) -> bool:
    """No description available."""
    ...

def obs_sceneitem_locked(item: obs_sceneitem_t) -> bool:
    """No description available."""
    ...

def obs_sceneitem_set_locked(item: obs_sceneitem_t, lock: bool) -> bool:
    """No description available."""
    ...

def sceneitems_match(scene: obs_scene_t, items: Any, size: int, order_matches: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_scene_reorder_items(scene: obs_scene_t, item_order: Any, item_order_size: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_scene_atomic_update(scene: obs_scene_t, func: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def crop_equal(crop1: Any, crop2: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_set_crop(item: obs_sceneitem_t, crop: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_get_crop(item: obs_sceneitem_t, crop: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_set_scale_filter(item: obs_sceneitem_t, filter: int) -> None:
    """No description available."""
    ...

def obs_sceneitem_get_scale_filter(item: obs_sceneitem_t) -> int:
    """No description available."""
    ...

def obs_sceneitem_set_blending_method(item: obs_sceneitem_t, method: int) -> None:
    """No description available."""
    ...

def obs_sceneitem_get_blending_method(item: obs_sceneitem_t) -> int:
    """No description available."""
    ...

def obs_sceneitem_set_blending_mode(item: obs_sceneitem_t, type: int) -> None:
    """No description available."""
    ...

def obs_sceneitem_get_blending_mode(item: obs_sceneitem_t) -> int:
    """No description available."""
    ...

def obs_sceneitem_defer_update_begin(item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_defer_update_end(item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_defer_group_resize_begin(item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_defer_group_resize_end(item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_get_id(item: obs_sceneitem_t) -> int:
    """No description available."""
    ...

def obs_sceneitem_set_id(sceneitem: obs_sceneitem_t, id: int) -> None:
    """No description available."""
    ...

def obs_sceneitem_get_private_settings(item: obs_sceneitem_t) -> obs_data_t:
    """No description available."""
    ...

def transform_val(v2: Any, transform: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def remove_group_transform(group: obs_sceneitem_t, item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def apply_group_transform(item: obs_sceneitem_t, group: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def resize_scene_base(scene: obs_scene_t, minv: Any, maxv: Any, scale: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_scene_add_group(scene: obs_scene_t, name: str) -> obs_sceneitem_t:
    """No description available."""
    ...

def obs_scene_add_group2(scene: obs_scene_t, name: str, signal: bool) -> obs_sceneitem_t:
    """No description available."""
    ...

def obs_scene_insert_group(scene: obs_scene_t, name: str, items: Any, count: int) -> obs_sceneitem_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_scene_insert_group2(scene: obs_scene_t, name: str, items: Any, count: int, signal: bool) -> obs_sceneitem_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_scene_get_group(scene: obs_scene_t, name: str) -> obs_sceneitem_t:
    """No description available."""
    ...

def obs_sceneitem_is_group(item: obs_sceneitem_t) -> bool:
    """No description available."""
    ...

def obs_sceneitem_group_get_scene(item: obs_sceneitem_t) -> obs_scene_t:
    """No description available."""
    ...

def obs_sceneitem_group_ungroup(item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_group_ungroup2(item: obs_sceneitem_t, signal: bool) -> None:
    """No description available."""
    ...

def obs_sceneitem_group_add_item(group: obs_sceneitem_t, item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_group_remove_item(group: obs_sceneitem_t, item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def build_current_order_info(scene: obs_scene_t, items_out: Any, size_out: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def sceneitems_match2(scene: obs_scene_t, items: Any, size: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_sceneitem_parent_group(scene: obs_scene_t, group_subitem: obs_sceneitem_t) -> obs_sceneitem_t:
    """No description available."""
    ...

def obs_sceneitem_move_hotkeys(parent: obs_scene_t, item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_scene_reorder_items2(scene: obs_scene_t, item_order: Any, item_order_size: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_get_group(scene: obs_scene_t, group_subitem: obs_sceneitem_t) -> obs_sceneitem_t:
    """No description available."""
    ...

def obs_source_is_group(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_type_is_group(id: str) -> bool:
    """No description available."""
    ...

def obs_source_is_scene(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_type_is_scene(id: str) -> bool:
    """No description available."""
    ...

def obs_scene_is_group(scene: obs_scene_t) -> bool:
    """No description available."""
    ...

def obs_sceneitem_group_enum_items(group: obs_sceneitem_t, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_force_update_transform(item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_set_transition(item: obs_sceneitem_t, show: bool, transition: obs_source_t) -> None:
    """No description available."""
    ...

def obs_sceneitem_get_transition(item: obs_sceneitem_t, show: bool) -> obs_source_t:
    """No description available."""
    ...

def obs_sceneitem_set_transition_duration(item: obs_sceneitem_t, show: bool, duration_ms: int) -> None:
    """No description available."""
    ...

def obs_sceneitem_get_transition_duration(item: obs_sceneitem_t, show: bool) -> int:
    """No description available."""
    ...

def obs_sceneitem_transition_stop(data: Any, calldata: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_do_transition(item: obs_sceneitem_t, visible: bool) -> None:
    """No description available."""
    ...

def obs_sceneitem_transition_load(item: Any, data: obs_data_t, show: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_sceneitem_transition_save(item: Any, show: bool) -> obs_data_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_scene_prune_sources(scene: obs_scene_t) -> None:
    """No description available."""
    ...

def obs_service_get_display_name(id: str) -> str:
    """No description available."""
    ...

def obs_service_get_module(id: str) -> obs_module_t:
    """No description available."""
    ...

def obs_service_load_state(id: str) -> int:
    """No description available."""
    ...

def obs_service_create_internal(id: str, name: str, settings: obs_data_t, hotkey_data: obs_data_t, private: bool) -> obs_service_t:
    """No description available."""
    ...

def obs_service_create(id: str, name: str, settings: obs_data_t, hotkey_data: obs_data_t) -> obs_service_t:
    """No description available."""
    ...

def obs_service_create_private(id: str, name: str, settings: obs_data_t) -> obs_service_t:
    """No description available."""
    ...

def actually_destroy_service(service: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_get_name(service: obs_service_t) -> str:
    """No description available."""
    ...

def obs_service_defaults(id: str) -> obs_data_t:
    """No description available."""
    ...

def obs_get_service_properties(id: str) -> obs_properties_t:
    """No description available."""
    ...

def obs_service_properties(service: obs_service_t) -> obs_properties_t:
    """No description available."""
    ...

def obs_service_get_type(service: obs_service_t) -> str:
    """No description available."""
    ...

def obs_service_update(service: obs_service_t, settings: obs_data_t) -> None:
    """No description available."""
    ...

def obs_service_get_settings(service: obs_service_t) -> obs_data_t:
    """No description available."""
    ...

def obs_service_get_signal_handler(service: obs_service_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_get_proc_handler(service: obs_service_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_apply_encoder_settings(service: obs_service_t, video_encoder_settings: obs_data_t, audio_encoder_settings: obs_data_t) -> None:
    """No description available."""
    ...

def obs_service_release(service: obs_service_t) -> None:
    """No description available."""
    ...

def obs_weak_service_addref(weak: obs_weak_service_t) -> None:
    """No description available."""
    ...

def obs_weak_service_release(weak: obs_weak_service_t) -> None:
    """No description available."""
    ...

def obs_service_get_ref(service: obs_service_t) -> obs_service_t:
    """No description available."""
    ...

def obs_service_get_weak_service(service: obs_service_t) -> obs_weak_service_t:
    """No description available."""
    ...

def obs_weak_service_get_service(weak: obs_weak_service_t) -> obs_service_t:
    """No description available."""
    ...

def obs_weak_service_references_service(weak: obs_weak_service_t, service: obs_service_t) -> bool:
    """No description available."""
    ...

def obs_service_get_type_data(service: obs_service_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_get_id(service: obs_service_t) -> str:
    """No description available."""
    ...

def obs_service_get_supported_resolutions(service: obs_service_t, resolutions: Any, count: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_get_max_fps(service: obs_service_t, fps: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_get_max_bitrate(service: obs_service_t, video_bitrate: Any, audio_bitrate: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_get_supported_video_codecs(service: obs_service_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_get_supported_audio_codecs(service: obs_service_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_get_protocol(service: obs_service_t) -> str:
    """No description available."""
    ...

def obs_service_get_preferred_output_type(service: obs_service_t) -> str:
    """No description available."""
    ...

def obs_service_get_connect_info(service: obs_service_t, type: int) -> str:
    """No description available."""
    ...

def obs_service_can_try_to_connect(service: obs_service_t) -> bool:
    """No description available."""
    ...

def ready_deinterlace_frames(source: obs_source_t, sys_time: int) -> bool:
    """No description available."""
    ...

def first_frame(s: obs_source_t) -> bool:
    """No description available."""
    ...

def uint64_diff(ts1: int, ts2: int) -> int:
    """No description available."""
    ...

def deinterlace_get_closest_frames(s: obs_source_t, sys_time: int) -> None:
    """No description available."""
    ...

def get_effect(mode: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def deinterlace_linear_required(mode: int) -> bool:
    """No description available."""
    ...

def enable_deinterlacing(source: obs_source_t, mode: int) -> None:
    """No description available."""
    ...

def disable_deinterlacing(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_set_deinterlace_mode(source: obs_source_t, mode: int) -> None:
    """No description available."""
    ...

def obs_source_get_deinterlace_mode(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_set_deinterlace_field_order(source: obs_source_t, field_order: int) -> None:
    """No description available."""
    ...

def obs_source_get_deinterlace_field_order(source: obs_source_t) -> int:
    """No description available."""
    ...

def transition_valid(transition: obs_source_t, func: str) -> bool:
    """No description available."""
    ...

def obs_transition_clear(transition: obs_source_t) -> None:
    """No description available."""
    ...

def get_cx(tr: obs_source_t) -> int:
    """No description available."""
    ...

def get_cy(tr: obs_source_t) -> int:
    """No description available."""
    ...

def recalculate_transition_matrix(tr: obs_source_t, idx: int) -> None:
    """No description available."""
    ...

def recalculate_transition_matrices(transition: obs_source_t) -> None:
    """No description available."""
    ...

def recalculate_transition_size(transition: obs_source_t) -> None:
    """No description available."""
    ...

def set_source(transition: obs_source_t, target: int, new_child: obs_source_t, callback: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_transition_get_source(transition: obs_source_t, target: int) -> obs_source_t:
    """No description available."""
    ...

def obs_transition_get_active_source(transition: obs_source_t) -> obs_source_t:
    """No description available."""
    ...

def activate_transition(transition: obs_source_t, idx: int, child: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_transition_is_active(transition: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_transition_start(transition: obs_source_t, mode: int, duration_ms: int, dest: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_transition_set_manual_torque(transition: obs_source_t, torque: float, clamp: float) -> None:
    """No description available."""
    ...

def obs_transition_set_manual_time(transition: obs_source_t, t: float) -> None:
    """No description available."""
    ...

def obs_transition_set(transition: obs_source_t, source: obs_source_t) -> None:
    """No description available."""
    ...

def calc_time(transition: obs_source_t, ts: int) -> float:
    """No description available."""
    ...

def get_video_time(transition: obs_source_t) -> float:
    """No description available."""
    ...

def obs_transition_get_time(transition: obs_source_t) -> float:
    """No description available."""
    ...

def get_texture(transition: obs_source_t, target: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_transition_set_scale_type(transition: obs_source_t, type: int) -> None:
    """No description available."""
    ...

def obs_transition_get_scale_type(transition: obs_source_t) -> int:
    """No description available."""
    ...

def obs_transition_set_alignment(transition: obs_source_t, alignment: int) -> None:
    """No description available."""
    ...

def obs_transition_get_alignment(transition: obs_source_t) -> int:
    """No description available."""
    ...

def obs_transition_set_size(transition: obs_source_t, cx: int, cy: int) -> None:
    """No description available."""
    ...

def obs_transition_get_size(transition: obs_source_t, cx: Any, cy: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def copy_transition_state(transition: obs_source_t, state: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def render_child(transition: obs_source_t, child: obs_source_t, idx: int, space: int) -> None:
    """No description available."""
    ...

def obs_transition_stop(transition: obs_source_t) -> None:
    """No description available."""
    ...

def handle_stop(transition: obs_source_t) -> None:
    """No description available."""
    ...

def obs_transition_force_stop(transition: obs_source_t) -> None:
    """No description available."""
    ...

def obs_transition_video_render(transition: obs_source_t, callback: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_transition_video_render2(transition: obs_source_t, callback: Any, placeholder_texture: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def mix_spaces(a: int, b: int) -> int:
    """No description available."""
    ...

def obs_transition_video_get_color_space(transition: obs_source_t) -> int:
    """No description available."""
    ...

def obs_transition_video_render_direct(transition: obs_source_t, target: int) -> bool:
    """No description available."""
    ...

def get_sample_time(transition: obs_source_t, sample_rate: int, sample: int, ts: int) -> float:
    """No description available."""
    ...

def mix_child(transition: obs_source_t, out: Any, in_: Any, count: int, sample_rate: int, ts: int, mix: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def process_audio(transition: obs_source_t, child: obs_source_t, audio: Any, min_ts: int, mixers: int, channels: int, sample_rate: int, mix: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def stop_audio(transition: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_transition_audio_render(transition: obs_source_t, ts_out: Any, audio: Any, mixers: int, channels: int, sample_rate: int, mix_a: Any, mix_b: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_transition_enable_fixed(transition: obs_source_t, enable: bool, duration_ms: int) -> None:
    """No description available."""
    ...

def obs_transition_fixed(transition: obs_source_t) -> bool:
    """No description available."""
    ...

def copy_source_state(tr_dest: obs_source_t, tr_source: obs_source_t, idx: int) -> obs_source_t:
    """No description available."""
    ...

def obs_transition_swap_begin(tr_dest: obs_source_t, tr_source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_transition_swap_end(tr_dest: obs_source_t, tr_source: obs_source_t) -> None:
    """No description available."""
    ...

def filter_compatible(source: obs_source_t, filter: obs_source_t) -> bool:
    """No description available."""
    ...

def data_valid(source: Any, f: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def deinterlacing_enabled(source: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def destroying(source: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_get_display_name(id: str) -> str:
    """No description available."""
    ...

def obs_source_get_module(id: str) -> obs_module_t:
    """No description available."""
    ...

def obs_source_load_state(id: str) -> int:
    """No description available."""
    ...

def allocate_audio_output_buffer(source: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def allocate_audio_mix_buffer(source: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def is_audio_source(source: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def is_composite_source(source: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def requires_canvas(source: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_init(source: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_init_finalize(source: Any, canvas: obs_canvas_t) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_hotkey_mute(data: Any, id: Any, key: obs_hotkey_t, pressed: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_hotkey_unmute(data: Any, id: Any, key: obs_hotkey_t, pressed: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_hotkey_push_to_mute(data: Any, id: Any, key: obs_hotkey_t, pressed: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_hotkey_push_to_talk(data: Any, id: Any, key: obs_hotkey_t, pressed: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_init_audio_hotkeys(source: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_audio_output_capture_device_activated(vptr: Any, cd: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def devices_match(id1: str, id2: str) -> bool:
    """No description available."""
    ...

def obs_source_audio_output_capture_device_changed(source: obs_source_t, device_id: str) -> None:
    """No description available."""
    ...

def obs_source_create_internal(id: str, name: str, uuid: str, settings: obs_data_t, hotkey_data: obs_data_t, private: bool, last_obs_ver: int, canvas: obs_canvas_t) -> obs_source_t:
    """No description available."""
    ...

def obs_source_create(id: str, name: str, settings: obs_data_t, hotkey_data: obs_data_t) -> obs_source_t:
    """No description available."""
    ...

def obs_source_create_private(id: str, name: str, settings: obs_data_t) -> obs_source_t:
    """No description available."""
    ...

def get_new_filter_name(dst: obs_source_t, name: str) -> str:
    """No description available."""
    ...

def duplicate_filters(dst: obs_source_t, src: obs_source_t, private: bool) -> None:
    """No description available."""
    ...

def obs_source_copy_filters(dst: obs_source_t, src: obs_source_t) -> None:
    """No description available."""
    ...

def duplicate_filter(dst: obs_source_t, filter: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_copy_single_filter(dst: obs_source_t, filter: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_duplicate(source: obs_source_t, new_name: str, create_private: bool) -> obs_source_t:
    """No description available."""
    ...

def obs_source_frame_init(frame: Any, format: int, width: int, height: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_frame_decref(frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_filter_remove_refless(source: obs_source_t, filter: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_destroy_defer(source: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_release(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_weak_source_addref(weak: obs_weak_source_t) -> None:
    """No description available."""
    ...

def obs_weak_source_release(weak: obs_weak_source_t) -> None:
    """No description available."""
    ...

def obs_source_get_ref(source: obs_source_t) -> obs_source_t:
    """No description available."""
    ...

def obs_source_get_weak_source(source: obs_source_t) -> obs_weak_source_t:
    """No description available."""
    ...

def obs_weak_source_get_source(weak: obs_weak_source_t) -> obs_source_t:
    """No description available."""
    ...

def obs_weak_source_expired(weak: obs_weak_source_t) -> bool:
    """No description available."""
    ...

def obs_weak_source_references_source(weak: obs_weak_source_t, source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_remove(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_removed(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_settings(id: str) -> obs_data_t:
    """No description available."""
    ...

def obs_get_source_defaults(id: str) -> obs_data_t:
    """No description available."""
    ...

def obs_get_source_properties(id: str) -> obs_properties_t:
    """No description available."""
    ...

def obs_source_get_missing_files(source: obs_source_t) -> obs_missing_files_t:
    """No description available."""
    ...

def obs_source_replace_missing_file(cb: Any, source: obs_source_t, new_path: str, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_is_source_configurable(id: str) -> bool:
    """No description available."""
    ...

def obs_source_configurable(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_properties(source: obs_source_t) -> obs_properties_t:
    """No description available."""
    ...

def obs_source_get_output_flags(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_get_source_output_flags(id: str) -> int:
    """No description available."""
    ...

def obs_source_deferred_update(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_update(source: obs_source_t, settings: obs_data_t) -> None:
    """No description available."""
    ...

def obs_source_reset_settings(source: obs_source_t, settings: obs_data_t) -> None:
    """No description available."""
    ...

def obs_source_update_properties(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_send_mouse_click(source: obs_source_t, event: Any, type: int, mouse_up: bool, click_count: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_send_mouse_move(source: obs_source_t, event: Any, mouse_leave: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_send_mouse_wheel(source: obs_source_t, event: Any, x_delta: int, y_delta: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_send_focus(source: obs_source_t, focus: bool) -> None:
    """No description available."""
    ...

def obs_source_send_key_click(source: obs_source_t, event: Any, key_up: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_get_texcoords_centered(source: obs_source_t) -> bool:
    """No description available."""
    ...

def activate_source(source: obs_source_t) -> None:
    """No description available."""
    ...

def deactivate_source(source: obs_source_t) -> None:
    """No description available."""
    ...

def show_source(source: obs_source_t) -> None:
    """No description available."""
    ...

def hide_source(source: obs_source_t) -> None:
    """No description available."""
    ...

def activate_tree(parent: obs_source_t, child: obs_source_t, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deactivate_tree(parent: obs_source_t, child: obs_source_t, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def show_tree(parent: obs_source_t, child: obs_source_t, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def hide_tree(parent: obs_source_t, child: obs_source_t, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_closest_frame(source: obs_source_t, sys_time: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def filter_frame(source: obs_source_t, ref_frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def process_media_actions(source: obs_source_t) -> None:
    """No description available."""
    ...

def async_tick(source: obs_source_t) -> None:
    """No description available."""
    ...

def conv_frames_to_time(sample_rate: Any, frames: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def conv_time_to_frames(sample_rate: Any, duration: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def reset_audio_timing(source: obs_source_t, timestamp: int, os_time: int) -> None:
    """No description available."""
    ...

def reset_audio_data(source: obs_source_t, os_time: int) -> None:
    """No description available."""
    ...

def handle_ts_jump(source: obs_source_t, expected: int, ts: int, diff: int, os_time: int) -> None:
    """No description available."""
    ...

def source_signal_audio_data(source: obs_source_t, in_: Any, muted: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_buf_placement(audio: Any, offset: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def source_output_audio_place(source: obs_source_t, in_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def source_output_audio_push_back(source: obs_source_t, in_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def source_muted(source: obs_source_t, os_time: int) -> bool:
    """No description available."""
    ...

def source_output_audio_data(source: obs_source_t, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_convert_type(format: int, full_range: bool, trc: int) -> int:
    """No description available."""
    ...

def set_packed422_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_packed444_alpha_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_planar444_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_planar444_16_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_planar444_alpha_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_planar444_16_alpha_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_planar420_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_planar420_alpha_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_planar422_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_planar422_16_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_planar422_alpha_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_nv12_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_y800_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_rgb_limited_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_bgr3_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_i010_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_p010_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_v210_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_r10l_sizes(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def init_gpu_conversion(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def upload_raw_frame(tex: Any, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def select_conversion_technique(format: int, full_range: bool, trc: int) -> str:
    """No description available."""
    ...

def need_linear_output(format: int) -> bool:
    """No description available."""
    ...

def set_eparam(effect: Any, name: str, val: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def update_async_texrender(source: Any, frame: Any, tex: Any, texrender: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_draw_texture(source: Any, effect: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def recreate_async_texture(source: obs_source_t, format: int) -> None:
    """No description available."""
    ...

def check_to_swap_bgrx_bgra(source: obs_source_t, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_update_async_video(source: obs_source_t) -> None:
    """No description available."""
    ...

def rotate_async_video(source: obs_source_t, rotation: int) -> None:
    """No description available."""
    ...

def obs_source_render_async_video(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_render_filters(source: obs_source_t) -> None:
    """No description available."""
    ...

def get_async_width(source: obs_source_t) -> int:
    """No description available."""
    ...

def get_async_height(source: obs_source_t) -> int:
    """No description available."""
    ...

def get_base_width(source: obs_source_t) -> int:
    """No description available."""
    ...

def get_base_height(source: obs_source_t) -> int:
    """No description available."""
    ...

def source_render(source: obs_source_t, effect: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_default_render(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_main_render(source: obs_source_t) -> None:
    """No description available."""
    ...

def ready_async_frame(source: obs_source_t, sys_time: int) -> bool:
    """No description available."""
    ...

def render_video(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_video_render(source: obs_source_t) -> None:
    """No description available."""
    ...

def get_recurse_width(source: obs_source_t) -> int:
    """No description available."""
    ...

def get_recurse_height(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_get_width(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_get_height(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_get_color_space(source: obs_source_t, count: int, preferred_spaces: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_get_base_width(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_get_base_height(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_filter_get_parent(filter: obs_source_t) -> obs_source_t:
    """No description available."""
    ...

def obs_filter_get_target(filter: obs_source_t) -> obs_source_t:
    """No description available."""
    ...

def obs_source_filter_add(source: obs_source_t, filter: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_filter_remove(source: obs_source_t, filter: obs_source_t) -> None:
    """No description available."""
    ...

def find_next_filter(source: obs_source_t, filter: obs_source_t, cur_idx: int) -> int:
    """No description available."""
    ...

def find_prev_filter(source: obs_source_t, filter: obs_source_t, cur_idx: int) -> int:
    """No description available."""
    ...

def reorder_filter_targets(source: obs_source_t) -> None:
    """No description available."""
    ...

def move_filter_dir(source: obs_source_t, filter: obs_source_t, movement: int) -> bool:
    """No description available."""
    ...

def obs_source_filter_set_order(source: obs_source_t, filter: obs_source_t, movement: int) -> None:
    """No description available."""
    ...

def obs_source_filter_get_index(source: obs_source_t, filter: obs_source_t) -> int:
    """No description available."""
    ...

def set_filter_index(source: obs_source_t, filter: obs_source_t, index: int) -> bool:
    """No description available."""
    ...

def obs_source_filter_set_index(source: obs_source_t, filter: obs_source_t, index: int) -> None:
    """No description available."""
    ...

def obs_source_get_settings(source: obs_source_t) -> obs_data_t:
    """No description available."""
    ...

def copy_frame_data_line(dst: Any, src: Any, plane: int, y: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def copy_frame_data_plane(dst: Any, src: Any, plane: int, lines: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def copy_frame_data(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_frame_copy(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def async_texture_changed(source: Any, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def free_async_cache(source: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def clean_cache(source: obs_source_t) -> None:
    """No description available."""
    ...

def cache_video(source: Any, frame: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_output_video_internal(source: obs_source_t, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_output_video(source: obs_source_t, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_output_video2(source: obs_source_t, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_set_async_rotation(source: obs_source_t, rotation: int) -> None:
    """No description available."""
    ...

def obs_source_output_cea708(source: obs_source_t, captions: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_add_caption_callback(source: obs_source_t, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_remove_caption_callback(source: obs_source_t, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def preload_frame_changed(source: obs_source_t, in_: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_preload_video_internal(source: obs_source_t, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_preload_video(source: obs_source_t, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_preload_video2(source: obs_source_t, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_show_preloaded_video(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_set_video_frame_internal(source: obs_source_t, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_set_video_frame(source: obs_source_t, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_set_video_frame2(source: obs_source_t, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def filter_async_audio(source: obs_source_t, in_: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def reset_resampler(source: obs_source_t, audio: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def copy_audio_data(source: obs_source_t, data: Any, frames: int, ts: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def downmix_to_mono_planar(source: Any, frames: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def process_audio_balancing(source: Any, frames: int, balance: float, type: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_output_audio(source: obs_source_t, audio: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_get_frame(source: obs_source_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_release_frame(source: obs_source_t, frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_get_name(source: obs_source_t) -> str:
    """No description available."""
    ...

def obs_source_get_uuid(source: obs_source_t) -> str:
    """No description available."""
    ...

def obs_source_set_name(source: obs_source_t, name: str) -> None:
    """No description available."""
    ...

def obs_source_get_type(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_get_id(source: obs_source_t) -> str:
    """No description available."""
    ...

def obs_source_get_unversioned_id(source: obs_source_t) -> str:
    """No description available."""
    ...

def render_filter_bypass(target: obs_source_t, effect: Any, tech_name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def render_filter_tex(tex: Any, effect: Any, width: int, height: int, tech_name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def can_bypass(target: obs_source_t, parent: obs_source_t, filter_flags: int, parent_flags: int, allow_direct: int, space: int) -> bool:
    """No description available."""
    ...

def obs_source_process_filter_begin(filter: obs_source_t, format: int, allow_direct: int) -> bool:
    """No description available."""
    ...

def obs_source_process_filter_begin_with_color_space(filter: obs_source_t, format: int, space: int, allow_direct: int) -> bool:
    """No description available."""
    ...

def obs_source_process_filter_tech_end(filter: obs_source_t, effect: Any, width: int, height: int, tech_name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_process_filter_end(filter: obs_source_t, effect: Any, width: int, height: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_skip_video_filter(filter: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_get_signal_handler(source: obs_source_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_get_proc_handler(source: obs_source_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_set_volume(source: obs_source_t, volume: float) -> None:
    """No description available."""
    ...

def obs_source_get_volume(source: obs_source_t) -> float:
    """No description available."""
    ...

def obs_source_set_sync_offset(source: obs_source_t, offset: int) -> None:
    """No description available."""
    ...

def obs_source_get_sync_offset(source: obs_source_t) -> int:
    """No description available."""
    ...

def enum_source_active_tree_callback(parent: obs_source_t, child: obs_source_t, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_enum_active_sources(source: obs_source_t, enum_callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_enum_active_tree(source: obs_source_t, enum_callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def enum_source_full_tree_callback(parent: obs_source_t, child: obs_source_t, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_enum_full_tree(source: obs_source_t, enum_callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def check_descendant(parent: obs_source_t, child: obs_source_t, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_add_active_child(parent: obs_source_t, child: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_remove_active_child(parent: obs_source_t, child: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_save(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_load(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_load2(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_active(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_showing(source: obs_source_t) -> bool:
    """No description available."""
    ...

def signal_flags_updated(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_set_flags(source: obs_source_t, flags: int) -> None:
    """No description available."""
    ...

def obs_source_set_default_flags(source: obs_source_t, flags: int) -> None:
    """No description available."""
    ...

def obs_source_get_flags(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_set_audio_mixers(source: obs_source_t, mixers: int) -> None:
    """No description available."""
    ...

def obs_source_get_audio_mixers(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_draw_set_color_matrix(color_matrix: Any, color_range_min: Any, color_range_max: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_draw(image: Any, x: int, y: int, cx: int, cy: int, flip: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_inc_showing(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_inc_active(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_dec_showing(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_dec_active(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_enum_filters(source: obs_source_t, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_set_hidden(source: obs_source_t, hidden: bool) -> None:
    """No description available."""
    ...

def obs_source_is_hidden(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_get_filter_by_name(source: obs_source_t, name: str) -> obs_source_t:
    """No description available."""
    ...

def obs_source_filter_count(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_enabled(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_set_enabled(source: obs_source_t, enabled: bool) -> None:
    """No description available."""
    ...

def obs_source_muted(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_set_muted(source: obs_source_t, muted: bool) -> None:
    """No description available."""
    ...

def source_signal_push_to_changed(source: obs_source_t, signal: str, enabled: bool) -> None:
    """No description available."""
    ...

def source_signal_push_to_delay(source: obs_source_t, signal: str, delay: int) -> None:
    """No description available."""
    ...

def obs_source_push_to_mute_enabled(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_enable_push_to_mute(source: obs_source_t, enabled: bool) -> None:
    """No description available."""
    ...

def obs_source_get_push_to_mute_delay(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_set_push_to_mute_delay(source: obs_source_t, delay: int) -> None:
    """No description available."""
    ...

def obs_source_push_to_talk_enabled(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_enable_push_to_talk(source: obs_source_t, enabled: bool) -> None:
    """No description available."""
    ...

def obs_source_get_push_to_talk_delay(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_set_push_to_talk_delay(source: obs_source_t, delay: int) -> None:
    """No description available."""
    ...

def obs_source_get_type_data(source: obs_source_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_source_volume(source: obs_source_t, os_time: int) -> float:
    """No description available."""
    ...

def multiply_output_audio(source: obs_source_t, mix: int, channels: int, vol: float) -> None:
    """No description available."""
    ...

def multiply_vol_data(source: obs_source_t, mix: int, channels: int, vol_data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def apply_audio_action(source: obs_source_t, action: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def apply_audio_actions(source: obs_source_t, channels: int, sample_rate: int) -> None:
    """No description available."""
    ...

def apply_audio_volume(source: obs_source_t, mixers: int, channels: int, sample_rate: int) -> None:
    """No description available."""
    ...

def custom_audio_render(source: obs_source_t, mixers: int, channels: int, sample_rate: int) -> None:
    """No description available."""
    ...

def audio_submix(source: obs_source_t, channels: int, sample_rate: int) -> None:
    """No description available."""
    ...

def process_audio_source_tick(source: obs_source_t, mixers: int, channels: int, sample_rate: int, size: int) -> None:
    """No description available."""
    ...

def obs_source_audio_pending(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_get_audio_timestamp(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_get_audio_mix(source: obs_source_t, audio: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_add_audio_pause_callback(source: obs_source_t, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_remove_audio_pause_callback(source: obs_source_t, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_add_audio_capture_callback(source: obs_source_t, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_remove_audio_capture_callback(source: obs_source_t, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_set_monitoring_type(source: obs_source_t, type: int) -> None:
    """No description available."""
    ...

def obs_source_get_monitoring_type(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_set_async_unbuffered(source: obs_source_t, unbuffered: bool) -> None:
    """No description available."""
    ...

def obs_source_async_unbuffered(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_get_private_settings(item: obs_source_t) -> obs_data_t:
    """No description available."""
    ...

def obs_source_set_async_decoupled(source: obs_source_t, decouple: bool) -> None:
    """No description available."""
    ...

def obs_source_async_decoupled(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_enable_source_type(name: str, enable: bool) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_get_speaker_layout(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_set_balance_value(source: obs_source_t, balance: float) -> None:
    """No description available."""
    ...

def obs_source_get_balance_value(source: obs_source_t) -> float:
    """No description available."""
    ...

def obs_source_set_audio_active(source: obs_source_t, active: bool) -> None:
    """No description available."""
    ...

def obs_source_audio_active(source: obs_source_t) -> bool:
    """No description available."""
    ...

def obs_source_get_last_obs_version(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_get_icon_type(id: str) -> int:
    """No description available."""
    ...

def obs_source_get_dark_icon(id: str) -> str:
    """No description available."""
    ...

def obs_source_get_light_icon(id: str) -> str:
    """No description available."""
    ...

def obs_source_media_play_pause(source: obs_source_t, pause: bool) -> None:
    """No description available."""
    ...

def obs_source_media_restart(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_media_stop(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_media_next(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_media_previous(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_media_get_duration(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_media_get_time(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_media_set_time(source: obs_source_t, ms: int) -> None:
    """No description available."""
    ...

def obs_source_media_get_state(source: obs_source_t) -> int:
    """No description available."""
    ...

def obs_source_media_started(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_media_ended(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_source_backup_filters(source: obs_source_t) -> obs_data_array_t:
    """No description available."""
    ...

def obs_source_restore_filters(source: obs_source_t, array: obs_data_array_t) -> None:
    """No description available."""
    ...

def obs_source_get_canvas(source: obs_source_t) -> obs_canvas_t:
    """No description available."""
    ...

def gpu_encode_thread(data: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def init_gpu_encoding(video: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def stop_gpu_encoding_thread(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def free_gpu_encoding(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def tick_sources(cur_time: int, last_time: int) -> int:
    """No description available."""
    ...

def render_displays() -> None:
    """No description available."""
    ...

def set_render_size(width: int, height: int) -> None:
    """No description available."""
    ...

def unmap_last_surface(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def can_reuse_mix_texture(mix: Any, idx: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def draw_mix_texture(mix_idx: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def render_main_texture(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_scale_effect_internal(mix: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def resolution_close(mix: Any, width: int, height: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_scale_effect(mix: Any, width: int, height: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def render_output_texture(mix: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def render_convert_plane(effect: Any, target: Any, tech_name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def render_convert_texture(video: Any, convert_textures: Any, texture: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def stage_output_texture(video: Any, cur_texture: int, convert_textures: Any, output_texture: Any, copy_surfaces: Any, channel_count: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def queue_frame(video: Any, raw_active: bool, vframe_info: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def encode_gpu(video: Any, raw_active: bool, vframe_info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def output_gpu_encoders(video: Any, raw_active: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def download_frame(video: Any, prev_texture: int, frame: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def set_gpu_converted_plane(width: int, height: int, linesize_input: int, linesize_output: int, in_: Any, out: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def set_gpu_converted_data(output: Any, input: Any, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def copy_rgbx_frame(output: Any, input: Any, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def output_video_data(video: Any, input_frame: Any, count: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_sleep(video: Any, p_time: Any, interval_ns: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def output_frame(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def output_frames() -> None:
    """No description available."""
    ...

def clear_base_frame_data(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def clear_raw_frame_data(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def clear_gpu_frame_data(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def execute_graphics_tasks() -> None:
    """No description available."""
    ...

def update_active_state(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def update_active_states() -> None:
    """No description available."""
    ...

def stop_requested() -> bool:
    """No description available."""
    ...

def obs_view_create() -> obs_view_t:
    """No description available."""
    ...

def obs_view_destroy(view: obs_view_t) -> None:
    """No description available."""
    ...

def obs_view_get_source(view: obs_view_t, channel: int) -> obs_source_t:
    """No description available."""
    ...

def obs_view_set_source(view: obs_view_t, channel: int, source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_view_render(view: obs_view_t) -> None:
    """No description available."""
    ...

def obs_view_add(view: obs_view_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_view_add2(view: obs_view_t, ovi: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_view_remove(view: obs_view_t) -> None:
    """No description available."""
    ...

def obs_view_enum_video_info(view: obs_view_t, enum_proc: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def exception_handler_data_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_proc(module: Any, func: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_dbghelp_imports(data: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def init_instruction_data(trace: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def init_sym_info(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def init_version_info(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def init_cpu_info(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def enum_all_modules(module_name: Any, module_base: Any, module_size: Any, data: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def init_module_info(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_win_release_id() -> str:
    """No description available."""
    ...

def write_header(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def enum_module(module_name: Any, module_base: Any, module_size: Any, info: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def walk_stack(data: Any, thread: Any, trace: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_thread_name(thread: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def write_thread_trace(data: Any, entry: Any, first_thread: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def write_thread_traces(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def write_module_list(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def handle_exception(data: Any, exception: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def exception_handler(exception: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def initialize_crash_handler() -> None:
    """No description available."""
    ...

def log_processor_info() -> None:
    """No description available."""
    ...

def log_lenovo_vantage() -> None:
    """No description available."""
    ...

def log_conflicting_software() -> None:
    """No description available."""
    ...

def log_windows_version() -> None:
    """No description available."""
    ...

def log_admin_status() -> None:
    """No description available."""
    ...

def log_gaming_features() -> None:
    """No description available."""
    ...

def get_str_for_state(state: int) -> str:
    """No description available."""
    ...

def get_str_for_type(type: int) -> str:
    """No description available."""
    ...

def log_security_products_by_type(prod_list: Any, type: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def log_security_products() -> None:
    """No description available."""
    ...

def get_virtual_key(key: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def vk_down(vk: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def reset_win32_symbol_paths() -> None:
    """No description available."""
    ...

def obs_init_win32_crash_handler() -> None:
    """No description available."""
    ...

def initialize_com() -> bool:
    """No description available."""
    ...

def uninitialize_com() -> None:
    """No description available."""
    ...

def make_video_info(vi: Any, ovi: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calc_gpu_conversion_sizes(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_init_gpu_conversion(video: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_init_gpu_copy_surfaces(video: Any, i: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_init_textures(video: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_init_graphics(ovi: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def set_video_matrix(video: Any, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_init_video_mix(ovi: Any, video: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def restore_canvases() -> bool:
    """No description available."""
    ...

def obs_init_video(ovi: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def stop_video() -> None:
    """No description available."""
    ...

def obs_free_render_textures(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_free_video() -> None:
    """No description available."""
    ...

def obs_free_graphics() -> None:
    """No description available."""
    ...

def set_monitoring_duplication_source(param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def apply_monitoring_deduplication(ignored: Any, cd: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def set_audio_thread(unused: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_init_audio(ai: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_free_audio() -> None:
    """No description available."""
    ...

def obs_init_data() -> bool:
    """No description available."""
    ...

def obs_main_view_free(view: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_free_data() -> None:
    """No description available."""
    ...

def obs_init_handlers() -> bool:
    """No description available."""
    ...

def obs_init_hotkeys() -> bool:
    """No description available."""
    ...

def stop_hotkeys() -> None:
    """No description available."""
    ...

def obs_free_hotkeys() -> None:
    """No description available."""
    ...

def submix_name(unused: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def obs_init(locale: str, module_config_path: str, store: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_find_data_file(file: str) -> str:
    """No description available."""
    ...

def obs_add_data_path(path: str) -> None:
    """No description available."""
    ...

def obs_remove_data_path(path: str) -> bool:
    """No description available."""
    ...

def obs_startup(locale: str, module_config_path: str, store: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_set_cmdline_args(argc: int, argv: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_cmdline_args() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_shutdown() -> None:
    """No description available."""
    ...

def obs_initialized() -> bool:
    """No description available."""
    ...

def obs_get_version() -> int:
    """No description available."""
    ...

def obs_get_version_string() -> str:
    """No description available."""
    ...

def obs_set_locale(locale: str) -> None:
    """No description available."""
    ...

def obs_get_locale() -> str:
    """No description available."""
    ...

def size_valid(width: int, height: int) -> bool:
    """No description available."""
    ...

def obs_reset_video(ovi: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def obs_reset_audio2(oai: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_reset_audio(oai: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_video_info(ovi: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_video_sdr_white_level() -> float:
    """No description available."""
    ...

def obs_get_video_hdr_nominal_peak_level() -> float:
    """No description available."""
    ...

def obs_set_video_levels(sdr_white_level: float, hdr_nominal_peak_level: float) -> None:
    """No description available."""
    ...

def obs_get_audio_info(oai: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_audio_info2(oai2: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_source_types(idx: int, id: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_input_types(idx: int, id: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_input_types2(idx: int, id: Any, unversioned_id: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_latest_input_type_id(unversioned_id: str) -> str:
    """No description available."""
    ...

def obs_enum_filter_types(idx: int, id: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_transition_types(idx: int, id: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_output_types(idx: int, id: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_encoder_types(idx: int, id: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_service_types(idx: int, id: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_enter_graphics() -> None:
    """No description available."""
    ...

def obs_leave_graphics() -> None:
    """No description available."""
    ...

def obs_get_audio() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_video() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_output_source(channel: int) -> obs_source_t:
    """No description available."""
    ...

def obs_set_output_source(channel: int, source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_canvas_enum_scenes(canvas: obs_canvas_t, enum_proc: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_scenes(enum_proc: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum(pstart: Any, mutex: Any, proc: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_uuid(pstart: Any, mutex: Any, proc: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_all_sources(enum_proc: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_outputs(enum_proc: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_encoders(enum_proc: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_services(enum_proc: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_canvases(enum_proc: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_context_by_name(vfirst: Any, name: str, mutex: Any, addref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_context_by_uuid(ptable: Any, uuid: str, mutex: Any, addref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_addref_safe_(ref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_output_addref_safe_(ref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_encoder_addref_safe_(ref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_service_addref_safe_(ref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_canvas_addref_safe_(ref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_source_by_name(name: str) -> obs_source_t:
    """No description available."""
    ...

def obs_get_source_by_uuid(uuid: str) -> obs_source_t:
    """No description available."""
    ...

def obs_get_canvas_by_name(name: str) -> obs_canvas_t:
    """No description available."""
    ...

def obs_get_canvas_by_uuid(uuid: str) -> obs_canvas_t:
    """No description available."""
    ...

def obs_canvas_get_source_by_name(canvas: obs_canvas_t, name: str) -> obs_source_t:
    """No description available."""
    ...

def obs_canvas_get_scene_by_name(canvas: obs_canvas_t, name: str) -> obs_scene_t:
    """No description available."""
    ...

def obs_get_transition_by_name(name: str) -> obs_source_t:
    """No description available."""
    ...

def obs_get_transition_by_uuid(uuid: str) -> obs_source_t:
    """No description available."""
    ...

def obs_get_output_by_name(name: str) -> obs_output_t:
    """No description available."""
    ...

def obs_get_encoder_by_name(name: str) -> obs_encoder_t:
    """No description available."""
    ...

def obs_get_service_by_name(name: str) -> obs_service_t:
    """No description available."""
    ...

def obs_get_base_effect(effect: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_signal_handler() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_proc_handler() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_render_canvas_texture_internal(canvas: obs_canvas_t, src_c: int, dest_c: int, src_a: int, dest_a: int) -> None:
    """No description available."""
    ...

def obs_render_main_texture() -> None:
    """No description available."""
    ...

def obs_render_main_texture_src_color_only() -> None:
    """No description available."""
    ...

def obs_render_canvas_texture(canvas: obs_canvas_t) -> None:
    """No description available."""
    ...

def obs_render_canvas_texture_src_color_only(canvas: obs_canvas_t) -> None:
    """No description available."""
    ...

def obs_get_main_texture() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_load_source_type(source_data: obs_data_t, is_private: bool) -> obs_source_t:
    """No description available."""
    ...

def obs_load_source(data: obs_data_t) -> obs_source_t:
    """No description available."""
    ...

def obs_load_private_source(data: obs_data_t) -> obs_source_t:
    """No description available."""
    ...

def obs_load_sources(array: obs_data_array_t, cb: Any, private_data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_save_source(source: obs_source_t) -> obs_data_t:
    """No description available."""
    ...

def obs_save_sources_filtered(cb: Any, data_: Any) -> obs_data_array_t:  # noqa: ANN401
    """No description available."""
    ...

def save_source_filter(data: Any, source: obs_source_t) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_save_sources() -> obs_data_array_t:
    """No description available."""
    ...

def obs_reset_source_uuids() -> None:
    """No description available."""
    ...

def dup_name(name: str, private: bool) -> str:
    """No description available."""
    ...

def obs_context_data_init_wrap(context: Any, type: int, settings: obs_data_t, name: str, uuid: str, hotkey_data: obs_data_t, private: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_context_deduplicate_name(phash: Any, name: str) -> str:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_profiler_name_store() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_video_frame_time() -> int:
    """No description available."""
    ...

def obs_get_active_fps() -> float:
    """No description available."""
    ...

def obs_get_average_frame_time_ns() -> int:
    """No description available."""
    ...

def obs_get_frame_interval_ns() -> int:
    """No description available."""
    ...

def obs_obj_get_type(obj: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def obs_obj_get_id(obj: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def obs_obj_invalid(obj: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_obj_get_data(obj: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_obj_is_private(obj: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_reset_audio_monitoring() -> None:
    """No description available."""
    ...

def check_all_aoc_sources(param: Any, src: obs_source_t) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_set_audio_monitoring_device(name: str, id: str) -> bool:
    """No description available."""
    ...

def obs_get_audio_monitoring_device(name: Any, id: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_add_main_rendered_callback(rendered: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_remove_main_rendered_callback(rendered: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_total_frames() -> int:
    """No description available."""
    ...

def obs_get_lagged_frames() -> int:
    """No description available."""
    ...

def obs_add_raw_video_callback(conversion: Any, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_add_raw_video_callback2(conversion: Any, frame_rate_divisor: int, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_remove_raw_video_callback(callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_add_raw_audio_callback(mix_idx: int, conversion: Any, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_remove_raw_audio_callback(mix_idx: int, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_apply_private_data(settings: obs_data_t) -> None:
    """No description available."""
    ...

def obs_set_private_data(settings: obs_data_t) -> None:
    """No description available."""
    ...

def obs_get_private_data() -> obs_data_t:
    """No description available."""
    ...

def obs_video_active() -> bool:
    """No description available."""
    ...

def obs_nv12_tex_active() -> bool:
    """No description available."""
    ...

def obs_p010_tex_active() -> bool:
    """No description available."""
    ...

def task_wait_callback(param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_in_task_thread(type: int) -> bool:
    """No description available."""
    ...

def obs_queue_task(type: int, task: Any, param: Any, wait: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_wait_for_destroy_queue() -> bool:
    """No description available."""
    ...

def set_ui_thread(unused: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_set_ui_task_handler(handler: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_object_get_ref(object: obs_object_t) -> obs_object_t:
    """No description available."""
    ...

def obs_object_release(object: obs_object_t) -> None:
    """No description available."""
    ...

def obs_weak_object_addref(weak: obs_weak_object_t) -> None:
    """No description available."""
    ...

def obs_weak_object_release(weak: obs_weak_object_t) -> None:
    """No description available."""
    ...

def obs_object_get_weak_object(object: obs_object_t) -> obs_weak_object_t:
    """No description available."""
    ...

def obs_weak_object_get_object(weak: obs_weak_object_t) -> obs_object_t:
    """No description available."""
    ...

def obs_weak_object_expired(weak: obs_weak_object_t) -> bool:
    """No description available."""
    ...

def obs_weak_object_references_object(weak: obs_weak_object_t, object: obs_object_t) -> bool:
    """No description available."""
    ...

def obs_is_output_protocol_registered(protocol: str) -> bool:
    """No description available."""
    ...

def obs_enum_output_protocols(idx: int, protocol: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_main_canvas() -> obs_canvas_t:
    """No description available."""
    ...

def obs_audio_monitoring_available() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_audio_monitoring_devices(cb: Any, data: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_scene_by_name(name: str) -> obs_scene_t:
    """No description available."""
    ...

def obs_group_or_scene_from_source(source: obs_source_t) -> obs_scene_t:
    """No description available."""
    ...

def obs_source_frame_free(frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_frame_create(format: int, width: int, height: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_source_frame_destroy(frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def OBSGetStrongRef(weak: obs_weak_object_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def OBSGetWeakRef(object: obs_object_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...
