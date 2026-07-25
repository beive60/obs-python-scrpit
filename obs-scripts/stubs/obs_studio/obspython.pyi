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
AUDIO_FORMAT_UNKNOWN: int = 0
AUDIO_FORMAT_U8BIT: int = 1
AUDIO_FORMAT_16BIT: int = 2
AUDIO_FORMAT_32BIT: int = 3
AUDIO_FORMAT_FLOAT: int = 4
AUDIO_FORMAT_U8BIT_PLANAR: int = 5
AUDIO_FORMAT_16BIT_PLANAR: int = 6
AUDIO_FORMAT_32BIT_PLANAR: int = 7
AUDIO_FORMAT_FLOAT_PLANAR: int = 8
SPEAKERS_UNKNOWN: int = 0
SPEAKERS_MONO: int = 1
SPEAKERS_STEREO: int = 2
SPEAKERS_2POINT1: int = 3
SPEAKERS_4POINT0: int = 4
SPEAKERS_4POINT1: int = 5
SPEAKERS_5POINT1: int = 6
SPEAKERS_7POINT1: int = 8
LOG_ERROR: int = 100
LOG_WARNING: int = 200
LOG_INFO: int = 300
LOG_DEBUG: int = 400
CALL_PARAM_TYPE_VOID: int = 0
CALL_PARAM_TYPE_INT: int = 1
CALL_PARAM_TYPE_FLOAT: int = 2
CALL_PARAM_TYPE_BOOL: int = 3
CALL_PARAM_TYPE_PTR: int = 4
CALL_PARAM_TYPE_STRING: int = 5
CFTOKEN_NONE: int = 0
CFTOKEN_NAME: int = 1
CFTOKEN_NUM: int = 2
CFTOKEN_SPACETAB: int = 3
CFTOKEN_NEWLINE: int = 4
CFTOKEN_STRING: int = 5
CFTOKEN_OTHER: int = 6
CONFIG_OPEN_EXISTING: int = 0
CONFIG_OPEN_ALWAYS: int = 1
EP_VAR_NONE: int = 0
EP_VAR_IN: int = EP_VAR_NONE
EP_VAR_INOUT: int = 2
EP_VAR_OUT: int = 3
EP_VAR_UNIFORM: int = 4
EFFECT_PARAM: int = 0
EFFECT_TECHNIQUE: int = 1
EFFECT_SAMPLER: int = 2
EFFECT_PASS: int = 3
EFFECT_ANNOTATION: int = 4
GS_POINTS: int = 0
GS_LINES: int = 1
GS_LINESTRIP: int = 2
GS_TRIS: int = 3
GS_TRISTRIP: int = 4
GS_UNKNOWN: int = 0
GS_A8: int = 1
GS_R8: int = 2
GS_RGBA: int = 3
GS_BGRX: int = 4
GS_BGRA: int = 5
GS_R10G10B10A2: int = 6
GS_RGBA16: int = 7
GS_R16: int = 8
GS_RGBA16F: int = 9
GS_RGBA32F: int = 10
GS_RG16F: int = 11
GS_RG32F: int = 12
GS_R16F: int = 13
GS_R32F: int = 14
GS_DXT1: int = 15
GS_DXT3: int = 16
GS_DXT5: int = 17
GS_R8G8: int = 18
GS_RGBA_UNORM: int = 19
GS_BGRX_UNORM: int = 20
GS_BGRA_UNORM: int = 21
GS_RG16: int = 22
GS_CS_SRGB: int = 0
GS_CS_SRGB_16F: int = 1
GS_CS_709_EXTENDED: int = 2
GS_CS_709_SCRGB: int = 3
GS_ZS_NONE: int = 0
GS_Z16: int = 1
GS_Z24_S8: int = 2
GS_Z32F: int = 3
GS_Z32F_S8X24: int = 4
GS_UNSIGNED_SHORT: int = 0
GS_UNSIGNED_LONG: int = 1
GS_BACK: int = 0
GS_FRONT: int = 1
GS_NEITHER: int = 2
GS_BLEND_ZERO: int = 0
GS_BLEND_ONE: int = 1
GS_BLEND_SRCCOLOR: int = 2
GS_BLEND_INVSRCCOLOR: int = 3
GS_BLEND_SRCALPHA: int = 4
GS_BLEND_INVSRCALPHA: int = 5
GS_BLEND_DSTCOLOR: int = 6
GS_BLEND_INVDSTCOLOR: int = 7
GS_BLEND_DSTALPHA: int = 8
GS_BLEND_INVDSTALPHA: int = 9
GS_BLEND_SRCALPHASAT: int = 10
GS_BLEND_OP_ADD: int = 0
GS_BLEND_OP_SUBTRACT: int = 1
GS_BLEND_OP_REVERSE_SUBTRACT: int = 2
GS_BLEND_OP_MIN: int = 3
GS_BLEND_OP_MAX: int = 4
GS_NEVER: int = 0
GS_LESS: int = 1
GS_LEQUAL: int = 2
GS_EQUAL: int = 3
GS_GEQUAL: int = 4
GS_GREATER: int = 5
GS_NOTEQUAL: int = 6
GS_ALWAYS: int = 7
GS_STENCIL_FRONT: int = 1
GS_STENCIL_BACK: int = 1
GS_STENCIL_BOTH: int = 2
GS_KEEP: int = 0
GS_ZERO: int = 1
GS_REPLACE: int = 2
GS_INCR: int = 3
GS_DECR: int = 4
GS_INVERT: int = 5
GS_POSITIVE_X: int = 0
GS_NEGATIVE_X: int = 1
GS_POSITIVE_Y: int = 2
GS_NEGATIVE_Y: int = 3
GS_POSITIVE_Z: int = 4
GS_NEGATIVE_Z: int = 5
GS_FILTER_POINT: int = 0
GS_FILTER_LINEAR: int = 1
GS_FILTER_ANISOTROPIC: int = 2
GS_FILTER_MIN_MAG_POINT_MIP_LINEAR: int = 3
GS_FILTER_MIN_POINT_MAG_LINEAR_MIP_POINT: int = 4
GS_FILTER_MIN_POINT_MAG_MIP_LINEAR: int = 5
GS_FILTER_MIN_LINEAR_MAG_MIP_POINT: int = 6
GS_FILTER_MIN_LINEAR_MAG_POINT_MIP_LINEAR: int = 7
GS_FILTER_MIN_MAG_LINEAR_MIP_POINT: int = 8
GS_ADDRESS_CLAMP: int = 0
GS_ADDRESS_WRAP: int = 1
GS_ADDRESS_MIRROR: int = 2
GS_ADDRESS_BORDER: int = 3
GS_ADDRESS_MIRRORONCE: int = 4
GS_TEXTURE_2D: int = 0
GS_TEXTURE_3D: int = 1
GS_TEXTURE_CUBE: int = 2
GS_SHADER_PARAM_UNKNOWN: int = 0
GS_SHADER_PARAM_BOOL: int = 1
GS_SHADER_PARAM_FLOAT: int = 2
GS_SHADER_PARAM_INT: int = 3
GS_SHADER_PARAM_STRING: int = 4
GS_SHADER_PARAM_VEC2: int = 5
GS_SHADER_PARAM_VEC3: int = 6
GS_SHADER_PARAM_VEC4: int = 7
GS_SHADER_PARAM_INT2: int = 8
GS_SHADER_PARAM_INT3: int = 9
GS_SHADER_PARAM_INT4: int = 10
GS_SHADER_PARAM_MATRIX4X4: int = 11
GS_SHADER_PARAM_TEXTURE: int = 12
GS_SHADER_VERTEX: int = 0
GS_SHADER_PIXEL: int = 1
GS_IMAGE_ALPHA_STRAIGHT: int = 0
GS_IMAGE_ALPHA_PREMULTIPLY_SRGB: int = 1
GS_IMAGE_ALPHA_PREMULTIPLY: int = 2
BASETOKEN_NONE: int = 0
BASETOKEN_ALPHA: int = 1
BASETOKEN_DIGIT: int = 2
BASETOKEN_WHITESPACE: int = 3
BASETOKEN_OTHER: int = 4
PARSE_WHITESPACE: int = 0
IGNORE_WHITESPACE: int = 1
GIF_WORKING: int = 1
GIF_OK: int = 0
GIF_INSUFFICIENT_FRAME_DATA: int = -1
GIF_FRAME_DATA_ERROR: int = -2
GIF_INSUFFICIENT_DATA: int = -3
GIF_DATA_ERROR: int = -4
GIF_INSUFFICIENT_MEMORY: int = -5
GIF_FRAME_NO_DISPLAY: int = -6
GIF_END_OF_FRAME: int = -7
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
OBS_FRONTEND_EVENT_STREAMING_STARTING: int = 0
OBS_FRONTEND_EVENT_STREAMING_STARTED: int = 1
OBS_FRONTEND_EVENT_STREAMING_STOPPING: int = 2
OBS_FRONTEND_EVENT_STREAMING_STOPPED: int = 3
OBS_FRONTEND_EVENT_RECORDING_STARTING: int = 4
OBS_FRONTEND_EVENT_RECORDING_STARTED: int = 5
OBS_FRONTEND_EVENT_RECORDING_STOPPING: int = 6
OBS_FRONTEND_EVENT_RECORDING_STOPPED: int = 7
OBS_FRONTEND_EVENT_SCENE_CHANGED: int = 8
OBS_FRONTEND_EVENT_SCENE_LIST_CHANGED: int = 9
OBS_FRONTEND_EVENT_TRANSITION_CHANGED: int = 10
OBS_FRONTEND_EVENT_TRANSITION_STOPPED: int = 11
OBS_FRONTEND_EVENT_TRANSITION_LIST_CHANGED: int = 12
OBS_FRONTEND_EVENT_SCENE_COLLECTION_CHANGED: int = 13
OBS_FRONTEND_EVENT_SCENE_COLLECTION_LIST_CHANGED: int = 14
OBS_FRONTEND_EVENT_PROFILE_CHANGED: int = 15
OBS_FRONTEND_EVENT_PROFILE_LIST_CHANGED: int = 16
OBS_FRONTEND_EVENT_EXIT: int = 17
OBS_FRONTEND_EVENT_REPLAY_BUFFER_STARTING: int = 18
OBS_FRONTEND_EVENT_REPLAY_BUFFER_STARTED: int = 19
OBS_FRONTEND_EVENT_REPLAY_BUFFER_STOPPING: int = 20
OBS_FRONTEND_EVENT_REPLAY_BUFFER_STOPPED: int = 21
OBS_FRONTEND_EVENT_STUDIO_MODE_ENABLED: int = 22
OBS_FRONTEND_EVENT_STUDIO_MODE_DISABLED: int = 23
OBS_FRONTEND_EVENT_PREVIEW_SCENE_CHANGED: int = 24
OBS_FRONTEND_EVENT_SCENE_COLLECTION_CLEANUP: int = 25
OBS_FRONTEND_EVENT_FINISHED_LOADING: int = 26
OBS_FRONTEND_EVENT_RECORDING_PAUSED: int = 27
OBS_FRONTEND_EVENT_RECORDING_UNPAUSED: int = 28
OBS_FRONTEND_EVENT_TRANSITION_DURATION_CHANGED: int = 29
OBS_FRONTEND_EVENT_REPLAY_BUFFER_SAVED: int = 30
OBS_FRONTEND_EVENT_VIRTUALCAM_STARTED: int = 31
OBS_FRONTEND_EVENT_VIRTUALCAM_STOPPED: int = 32
OBS_FRONTEND_EVENT_TBAR_VALUE_CHANGED: int = 33
OBS_FRONTEND_EVENT_SCENE_COLLECTION_CHANGING: int = 34
OBS_FRONTEND_EVENT_PROFILE_CHANGING: int = 35
OBS_FRONTEND_EVENT_SCRIPTING_SHUTDOWN: int = 36
OBS_FRONTEND_EVENT_PROFILE_RENAMED: int = 37
OBS_FRONTEND_EVENT_SCENE_COLLECTION_RENAMED: int = 38
OBS_FRONTEND_EVENT_THEME_CHANGED: int = 39
OBS_FRONTEND_EVENT_SCREENSHOT_TAKEN: int = 40
OBS_FRONTEND_EVENT_CANVAS_ADDED: int = 41
OBS_FRONTEND_EVENT_CANVAS_REMOVED: int = 42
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
FREEDESKTOP_SS: int = 0
FREEDESKTOP_PM: int = 1
MATE_SM: int = 2
GNOME_SM: int = 3
SERIALIZE_SEEK_START: int = 0
SERIALIZE_SEEK_CURRENT: int = 1
SERIALIZE_SEEK_END: int = 2
SHADER_VAR_NONE: int = 0
SHADER_VAR_IN: int = SHADER_VAR_NONE
SHADER_VAR_INOUT: int = 2
SHADER_VAR_OUT: int = 3
SHADER_VAR_UNIFORM: int = 4
SHADER_VAR_CONST: int = 5
OS_EVENT_TYPE_AUTO: int = 0
OS_EVENT_TYPE_MANUAL: int = 1
VIDEO_FORMAT_NONE: int = 0
VIDEO_FORMAT_I420: int = 1
VIDEO_FORMAT_NV12: int = 2
VIDEO_FORMAT_YVYU: int = 3
VIDEO_FORMAT_YUY2: int = 4
VIDEO_FORMAT_UYVY: int = 5
VIDEO_FORMAT_RGBA: int = 6
VIDEO_FORMAT_BGRA: int = 7
VIDEO_FORMAT_BGRX: int = 8
VIDEO_FORMAT_Y800: int = 9
VIDEO_FORMAT_I444: int = 10
VIDEO_FORMAT_BGR3: int = 11
VIDEO_FORMAT_I422: int = 12
VIDEO_FORMAT_I40A: int = 13
VIDEO_FORMAT_I42A: int = 14
VIDEO_FORMAT_YUVA: int = 15
VIDEO_FORMAT_AYUV: int = 16
VIDEO_FORMAT_I010: int = 17
VIDEO_FORMAT_P010: int = 18
VIDEO_FORMAT_I210: int = 19
VIDEO_FORMAT_I412: int = 20
VIDEO_FORMAT_YA2L: int = 21
VIDEO_FORMAT_P216: int = 22
VIDEO_FORMAT_P416: int = 23
VIDEO_FORMAT_V210: int = 24
VIDEO_FORMAT_R10L: int = 25
VIDEO_TRC_DEFAULT: int = 0
VIDEO_TRC_SRGB: int = 1
VIDEO_TRC_PQ: int = 2
VIDEO_TRC_HLG: int = 3
VIDEO_CS_DEFAULT: int = 0
VIDEO_CS_601: int = 1
VIDEO_CS_709: int = 2
VIDEO_CS_SRGB: int = 3
VIDEO_CS_2100_PQ: int = 4
VIDEO_CS_2100_HLG: int = 5
VIDEO_RANGE_DEFAULT: int = 0
VIDEO_RANGE_PARTIAL: int = 1
VIDEO_RANGE_FULL: int = 2
VIDEO_SCALE_DEFAULT: int = 0
VIDEO_SCALE_POINT: int = 1
VIDEO_SCALE_FAST_BILINEAR: int = 2
VIDEO_SCALE_BILINEAR: int = 3
VIDEO_SCALE_BICUBIC: int = 4
WINDOW_PRIORITY_CLASS: int = 0
WINDOW_PRIORITY_TITLE: int = 1
WINDOW_PRIORITY_EXE: int = 2
INCLUDE_MINIMIZED: int = 0
EXCLUDE_MINIMIZED: int = 1

def array_output_write(param: Any, data: Any, size: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def array_output_get_pos(param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def array_output_seek(param: Any, offset: int, seek_type: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def array_output_serializer_init(s: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def array_output_serializer_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def array_output_serializer_reset(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_get_profiler_name_store() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def audio_input_free(input: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def resample_audio_output(input: Any, data: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def do_audio_output(audio: Any, mix_idx: int, timestamp: int, frames: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def clamp_audio_output(audio: Any, bytes: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def input_and_output(audio: Any, audio_time: int, prev_time: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def audio_thread(param: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def audio_get_input_idx(audio: Any, mix_idx: int, callback: Any, param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def audio_input_init(input: Any, audio: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def audio_output_connect(audio: Any, mi: int, conversion: Any, callback: Any, param: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def audio_output_disconnect(audio: Any, mix_idx: int, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def valid_audio_params(info: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def audio_output_open(audio: Any, info: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def audio_output_close(audio: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def audio_output_get_info(audio: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def audio_output_active(audio: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def audio_output_get_block_size(audio: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def audio_output_get_planes(audio: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def audio_output_get_channels(audio: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def audio_output_get_sample_rate(audio: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def get_audio_channels(speakers: int) -> int:
    """No description available."""
    ...

def get_audio_bytes_per_channel(format: int) -> int:
    """No description available."""
    ...

def is_audio_planar(format: int) -> bool:
    """No description available."""
    ...

def get_audio_planes(format: int, speakers: int) -> int:
    """No description available."""
    ...

def get_audio_size(format: int, speakers: int, frames: int) -> int:
    """No description available."""
    ...

def get_total_audio_size(format: int, speakers: int, frames: int) -> int:
    """No description available."""
    ...

def audio_frames_to_ns(sample_rate: int, frames: int) -> int:
    """No description available."""
    ...

def ns_to_audio_frames(sample_rate: int, frames: int) -> int:
    """No description available."""
    ...

def mul_to_db(mul: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def db_to_mul(db: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def convert_audio_format(format: int) -> int:
    """No description available."""
    ...

def audio_resampler_create(dst: Any, src: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def audio_resampler_destroy(rs: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def audio_resampler_resample(rs: Any, output: Any, out_frames: Any, ts_offset: Any, input: Any, in_frames: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def axisang_from_quat(dst: Any, q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def axisang_zero(dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def axisang_copy(dst: Any, aa: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def axisang_set(dst: Any, x: float, y: float, z: float, w: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def def_log_handler(log_level: int, format: str, args: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def def_crash_handler(format: str, args: Any, param: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def base_get_log_handler(handler: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def base_set_log_handler(handler: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bitstream_reader_init(r: Any, data: Any, len: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bitstream_reader_read_bit(r: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def bitstream_reader_read_bits(r: Any, bits: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def bitstream_reader_r8(r: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def bitstream_reader_r16(r: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def a_malloc(size: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def a_realloc(ptr: Any, size: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def a_free(ptr: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bmalloc(size: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def brealloc(ptr: Any, size: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def bfree(ptr: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bnum_allocs() -> int:
    """No description available."""
    ...

def base_get_alignment() -> int:
    """No description available."""
    ...

def bmemdup(ptr: Any, size: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def bzalloc(size: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def bstrdup_n(str: str, n: int) -> str:
    """No description available."""
    ...

def bwstrdup_n(str: Any, n: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def bstrdup(str: str) -> str:
    """No description available."""
    ...

def bwstrdup(str: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def bounds_move(dst: Any, b: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bounds_scale(dst: Any, b: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bounds_merge(dst: Any, b1: Any, b2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bounds_merge_point(dst: Any, b: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bounds_get_point(dst: Any, b: Any, i: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bounds_get_center(dst: Any, b: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bounds_transform(dst: Any, b: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bounds_transform3x4(dst: Any, b: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bounds_intersection_ray(b: Any, orig: Any, dir: Any, t: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def bounds_intersection_line(b: Any, p1: Any, p2: Any, t: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def bounds_plane_test(b: Any, p: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def bounds_under_plane(b: Any, p: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def bounds_intersects(b: Any, test: Any, epsilon: float) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def bounds_intersects_obb(b: Any, test: Any, m: Any, epsilon: float) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def bounds_intersects_obb3x4(b: Any, test: Any, m: Any, epsilon: float) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def vec3or_offset_len(b: Any, v: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def bounds_min_dist(b: Any, p: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def bounds_zero(dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bounds_copy(dst: Any, b: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bounds_inside(b: Any, test: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def bounds_vec3_inside(b: Any, v: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def bounds_intersects_ray(b: Any, orig: Any, dir: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def bounds_intersects_line(b: Any, p1: Any, p2: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def io_thread(opaque: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def file_output_seek(opaque: Any, offset: int, seek_type: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def max(a: int, b: int) -> int:
    """No description available."""
    ...

def min(a: int, b: int) -> int:
    """No description available."""
    ...

def file_output_write(opaque: Any, buf: Any, buf_size: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def file_output_get_pos(opaque: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def buffered_file_serializer_init_defaults(s: Any, path: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def buffered_file_serializer_init(s: Any, path: str, max_bufsize: int, chunk_size: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def buffered_file_serializer_free(s: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cd_serialize_size(pos: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def cd_serialize_string(pos: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def cd_getparam(data: Any, name: str, pos: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cd_copy_string(pos: Any, str: str, len: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cd_copy_data(pos: Any, in_: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cd_set_first_param(data: Any, name: str, in_: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cd_ensure_capacity(data: Any, pos: Any, new_size: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def calldata_get_data(data: Any, name: str, out: Any, size: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def calldata_set_data(data: Any, name: str, in_: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calldata_get_string(data: Any, name: str, str: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def calldata_init(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calldata_clear(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calldata_init_fixed(data: Any, stack: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calldata_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calldata_create() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def calldata_destroy(cd: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calldata_get_int(data: Any, name: str, val: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def calldata_get_float(data: Any, name: str, val: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def calldata_get_bool(data: Any, name: str, val: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def calldata_get_ptr(data: Any, name: str, p_ptr: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def calldata_int(data: Any, name: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def calldata_float(data: Any, name: str) -> float:  # noqa: ANN401
    """No description available."""
    ...

def calldata_bool(data: Any, name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def calldata_ptr(data: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def calldata_string(data: Any, name: str) -> str:  # noqa: ANN401
    """No description available."""
    ...

def calldata_set_int(data: Any, name: str, val: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calldata_set_float(data: Any, name: str, val: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calldata_set_bool(data: Any, name: str, val: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calldata_set_ptr(data: Any, name: str, ptr: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calldata_set_string(data: Any, name: str, str: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_convert_from_escape_literal(p_dst: Any, p_src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_literal_to_str(literal: str, count: int) -> str:
    """No description available."""
    ...

def cf_is_token_break(start_token: Any, token: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_is_splice(array: str) -> bool:
    """No description available."""
    ...

def cf_pass_any_splices(parray: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_is_comment(array: str) -> bool:
    """No description available."""
    ...

def cf_lexer_process_comment(lex: Any, out_token: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_lexer_write_strref(lex: Any, ref: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_lexer_is_include(lex: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_lexer_getstrtoken(lex: Any, out_token: Any, delimiter: str, allow_escaped_delimiters: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_lexer_process_string(lex: Any, out_token: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_get_token_type(token: Any, start_token: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def cf_lexer_nexttoken(lex: Any, out_token: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_lexer_init(lex: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_lexer_free(lex: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_lexer_lex(lex: Any, str: str, file: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def macro_param_init(param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def macro_param_free(param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def macro_params_init(params: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def macro_params_free(params: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_macro_param(params: Any, name: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocessor(pp: Any, if_block: bool, p_cur_token: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_tokens(pp: Any, if_block: bool, p_cur_token: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def go_to_newline(p_cur_token: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def next_token(p_cur_token: Any, preprocessor: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_gettokenoffset(pp: Any, token: Any, row: Any, col: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_addew(pp: Any, token: Any, message: str, error_level: int, val1: str, val2: str, val3: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_adderror(pp: Any, token: Any, error: str, val1: str, val2: str, val3: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_addwarning(pp: Any, token: Any, warning: str, val1: str, val2: str, val3: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_adderror_expecting(pp: Any, token: Any, expecting: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_adderror_expected_newline(pp: Any, token: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_adderror_unexpected_endif_eof(pp: Any, token: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_adderror_unexpected_eof(pp: Any, token: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def insert_path(pp: Any, str_file: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_include_file(pp: Any, file_token: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def is_sys_include(ref: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def is_loc_include(ref: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_include(pp: Any, p_cur_token: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_macro_params(pp: Any, def_: Any, p_cur_token: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_get_def_idx(pp: Any, def_name: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_get_def(pp: Any, def_name: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_get_def_value(pp: Any, def_name: Any, value: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def append_space(pp: Any, tokens: Any, base: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def append_end_token(tokens: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_define(pp: Any, p_cur_token: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_remove_def_strref(pp: Any, ref: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_undef(pp: Any, p_cur_token: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_subblock(pp: Any, ignore: bool, p_cur_token: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_if(pp: Any, p_cur_token: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_ifdef(pp: Any, ifnot: bool, p_cur_token: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_addtoken(pp: Any, dst: Any, p_cur_token: Any, base: Any, params: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_save_macro_param(pp: Any, p_cur_token: Any, param: Any, base: Any, cur_params: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def param_is_whitespace(param: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_save_macro_params(pp: Any, p_cur_token: Any, def_: Any, base: Any, cur_params: Any, dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_unwrap_param(pp: Any, dst: Any, p_cur_token: Any, base: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess_unwrap_define(pp: Any, dst: Any, p_cur_token: Any, base: Any, def_: Any, cur_params: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocessor_init(pp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocessor_free(pp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocess(pp: Any, lex: Any, ed: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocessor_add_def(pp: Any, def_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocessor_remove_def(pp: Any, def_name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def DARRAY(arg1: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def cf_token_clear(t: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_token_copy(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_token_add(dst: Any, add: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_lexer_get_tokens(lex: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def cf_def_init(cfd: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_def_addparam(cfd: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_def_addtoken(cfd: Any, token: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_def_getparam(cfd: Any, idx: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def cf_def_free(cfd: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocessor_add_sys_include_dir(pp: Any, include_dir: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_preprocessor_get_tokens(pp: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def cf_pass_pair(p: Any, in_: str, out: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_parser_init(parser: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_parser_free(parser: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_parser_parse(parser: Any, str: str, file: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_adderror_syntax_error(p: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_next_token(p: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_next_valid_token(p: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_go_to_token(p: Any, str1: str, str2: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_go_to_valid_token(p: Any, str1: str, str2: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_go_to_token_type(p: Any, type: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_token_should_be(p: Any, str: str, goto1: str, goto2: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def cf_next_token_should_be(p: Any, str: str, goto1: str, goto2: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def cf_peek_token(p: Any, peek: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_peek_valid_token(p: Any, peek: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_token_is(p: Any, val: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def cf_token_is_type(p: Any, type: int, type_expected: str, goto_token: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def cf_copy_token(p: Any, dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cf_get_name(p: Any, dst: Any, name: str, goto_token: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def cf_next_name(p: Any, dst: Any, name: str, goto_token: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def cf_next_token_copy(p: Any, dst: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def cf_get_name_ref(p: Any, dst: Any, name: str, goto_token: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def cf_next_name_ref(p: Any, dst: Any, name: str, goto_token: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def cfstr_copy_cstr(cfstr: Any, cfstr_enc: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def cfstr_copy_dstr(cfstr: Any, cfstr_enc: Any, str: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def BPtr(arg1: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def Get() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def Clear() -> None:
    """No description available."""
    ...

def CoTaskMemPtr() -> None:
    """No description available."""
    ...

def Kill() -> None:
    """No description available."""
    ...

def Replace(p: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ComPtr() -> None:
    """No description available."""
    ...

def Detach() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def CopyTo(out: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def Release() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def Assign() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def Set(p: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ConfigFile(arg1: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def Create(file: str) -> bool:
    """No description available."""
    ...

def Swap(other: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def OpenString(str: str) -> int:
    """No description available."""
    ...

def Open(file: str, openType: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def Save() -> int:
    """No description available."""
    ...

def SaveSafe(temp_ext: str, backup_ext: str) -> int:
    """No description available."""
    ...

def Close() -> None:
    """No description available."""
    ...

def DStr(arg1: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def OBSPtr() -> None:
    """No description available."""
    ...

def OBSRef(val_: Any, arg2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def OBSRefAutoRelease() -> None:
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

def TextLookup(arg1: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def GetString(lookupVal: str) -> str:
    """No description available."""
    ...

def WinHandle() -> None:
    """No description available."""
    ...

def Valid() -> bool:
    """No description available."""
    ...

def WinModule() -> None:
    """No description available."""
    ...

def config_item_free(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_section_free(section: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_create(file: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def config_parse_string(lex: Any, ref: Any, end: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def unescape(str: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_add_item(items: Any, name: Any, value: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_parse_section(section: Any, lex: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def parse_config_data(sections: Any, lex: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_parse_file(sections: Any, file: str, always_open: bool) -> int:  # noqa: ANN401
    """No description available."""
    ...

def config_open(config: Any, file: str, open_type: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def config_open_string(config: Any, str: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def config_open_defaults(config: Any, file: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def config_save(config: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def config_save_safe(config: Any, temp_ext: str, backup_ext: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def config_close(config: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_num_sections(config: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def config_get_section(config: Any, idx: int) -> str:  # noqa: ANN401
    """No description available."""
    ...

def config_find_item(sections: Any, section: str, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def config_set_item(config: Any, sections: Any, section: str, name: str, value: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_set_item_default(config: Any, section: str, name: str, value: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_set_string(config: Any, section: str, name: str, value: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_set_int(config: Any, section: str, name: str, value: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_set_uint(config: Any, section: str, name: str, value: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_set_bool(config: Any, section: str, name: str, value: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_set_double(config: Any, section: str, name: str, value: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_set_default_string(config: Any, section: str, name: str, value: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_set_default_int(config: Any, section: str, name: str, value: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_set_default_uint(config: Any, section: str, name: str, value: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_set_default_bool(config: Any, section: str, name: str, value: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_set_default_double(config: Any, section: str, name: str, value: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def config_get_string(config: Any, section: str, name: str) -> str:  # noqa: ANN401
    """No description available."""
    ...

def str_to_int64(str: str) -> int:
    """No description available."""
    ...

def str_to_uint64(str: str) -> int:
    """No description available."""
    ...

def config_get_int(config: Any, section: str, name: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def config_get_uint(config: Any, section: str, name: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def config_get_bool(config: Any, section: str, name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def config_get_double(config: Any, section: str, name: str) -> float:  # noqa: ANN401
    """No description available."""
    ...

def config_remove_value(config: Any, section: str, name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def config_get_default_string(config: Any, section: str, name: str) -> str:  # noqa: ANN401
    """No description available."""
    ...

def config_get_default_int(config: Any, section: str, name: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def config_get_default_uint(config: Any, section: str, name: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def config_get_default_bool(config: Any, section: str, name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def config_get_default_double(config: Any, section: str, name: str) -> float:  # noqa: ANN401
    """No description available."""
    ...

def config_has_user_value(config: Any, section: str, name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def config_has_default_value(config: Any, section: str, name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_audio_monitoring_device(cb: Any, data: Any, id: Any, allow_inputs: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def enum_audio_devices(cb: Any, data: Any, allow_inputs: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_enum_audio_monitoring_devices(cb: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def alloc_default_id(data: Any, name: str, id: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_default_id(p_id: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def enum_device_name(data: Any, name: str, id: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def devices_match(id1: str, id2: str) -> bool:
    """No description available."""
    ...

def device_is_input(device: str) -> bool:
    """No description available."""
    ...

def find_loopback_cb(param: Any, name: str, id: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_desktop_default_id(p_id: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_audio_monitoring_available() -> bool:
    """No description available."""
    ...

def fill_buffer(monitor: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def on_audio_pause(data: Any, calldata: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def on_audio_playback(param: Any, source: obs_source_t, audio_data: Any, __unused: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def buffer_audio(data: Any, aq: Any, buf: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def audio_monitor_init(monitor: Any, source: obs_source_t) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def audio_monitor_free(monitor: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def audio_monitor_init_final(monitor: Any) -> None:  # noqa: ANN401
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

def calc_crc32(crc: int, buf: Any, size: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def darray_init(dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_free(dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_alloc_size(element_size: Any, da: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def darray_item(element_size: Any, da: Any, idx: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def darray_end(element_size: Any, da: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def darray_reserve(element_size: Any, dst: Any, capacity: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_ensure_capacity(element_size: Any, dst: Any, new_size: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_clear(dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_resize(element_size: Any, dst: Any, size: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_copy(element_size: Any, dst: Any, da: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_copy_array(element_size: Any, dst: Any, array: Any, num: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_move(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_find(element_size: Any, da: Any, item: Any, idx: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def darray_push_back(element_size: Any, dst: Any, item: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def darray_push_back_new(element_size: Any, dst: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def darray_push_back_array(element_size: Any, dst: Any, array: Any, num: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def darray_push_back_darray(element_size: Any, dst: Any, da: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def darray_insert(element_size: Any, dst: Any, idx: Any, item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_insert_new(element_size: Any, dst: Any, idx: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def darray_insert_array(element_size: Any, dst: Any, idx: Any, array: Any, num: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_insert_darray(element_size: Any, dst: Any, idx: Any, da: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_erase(element_size: Any, dst: Any, idx: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_erase_item(element_size: Any, dst: Any, item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_erase_range(element_size: Any, dst: Any, start: Any, end: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_pop_front(element_size: Any, dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_pop_back(element_size: Any, dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_join(element_size: Any, dst: Any, da: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_split(element_size: Any, dst1: Any, dst2: Any, da: Any, idx: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_move_item(element_size: Any, dst: Any, from_: Any, to: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def darray_swap(element_size: Any, dst: Any, a: Any, b: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def err_specifier_exists(cfp: Any, storage: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def err_reserved_name(cfp: Any, name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def err_existing_name(cfp: Any, name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def is_in_out_specifier(cfp: Any, name: Any, type: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_type(ref: Any, type: Any, is_return: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def is_reserved_name(str: str) -> bool:
    """No description available."""
    ...

def name_exists(decl: Any, name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def parse_param(cfp: Any, decl: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def parse_params(cfp: Any, decl: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def print_errors(cfp: Any, decl_string: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def parse_decl_string(decl: Any, decl_string: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def decl_param_free(param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def decl_info_free(decl: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_init(dq: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_free(dq: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_reorder_data(dq: Any, new_capacity: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_ensure_capacity(dq: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_reserve(dq: Any, capacity: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_upsize(dq: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_place(dq: Any, position: int, data: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_push_back(dq: Any, data: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_push_front(dq: Any, data: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_push_back_zero(dq: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_push_front_zero(dq: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_peek_front(dq: Any, data: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_peek_back(dq: Any, data: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_pop_front(dq: Any, data: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_pop_back(dq: Any, data: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deque_data(dq: Any, idx: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def enum_graphics_device_luids(device_luid: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def device_get_name() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gpu_get_driver_version() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gpu_get_renderer() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gpu_get_dmem() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gpu_get_smem() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_get_type() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_enum_adapters(device: Any, callback: Any, param: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_preprocessor_name() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_create(device: Any, adapter: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_destroy(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_enter_context(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_leave_context(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_get_device_obj(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_swapchain_create(device: Any, data: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_resize(device: Any, x: int, y: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_get_color_space(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_update_color_space(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_get_size(device: Any, x: Any, y: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_get_width(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_get_height(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_texture_create(device: Any, width: int, height: int, color_format: int, levels: int, data: Any, flags: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_cubetexture_create(device: Any, size: int, color_format: int, levels: int, data: Any, flags: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_voltexture_create(device: Any, width: int, height: int, depth: int, color_format: int, levels: int, data: Any, flags: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_zstencil_create(device: Any, width: int, height: int, format: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_stagesurface_create(device: Any, width: int, height: int, color_format: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_samplerstate_create(device: Any, info: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_vertexshader_create(device: Any, shader: str, file: str, error_string: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_pixelshader_create(device: Any, shader: str, file: str, error_string: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_vertexbuffer_create(device: Any, data: Any, flags: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_indexbuffer_create(device: Any, type: int, indices: Any, num: int, flags: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_timer_create(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_timer_range_create(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_get_texture_type(texture: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_load_vertexbuffer(device: Any, vertbuffer: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_load_indexbuffer(device: Any, indexbuffer: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_load_texture(device: Any, tex: Any, unit: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_load_texture_srgb(device: Any, tex: Any, unit: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_load_samplerstate(device: Any, samplerstate: Any, unit: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_load_vertexshader(device: Any, vertshader: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_load_pixelshader(device: Any, pixelshader: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_load_default_samplerstate(device: Any, b_3d: bool, unit: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_get_vertex_shader(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_get_pixel_shader(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_get_render_target(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_get_zstencil_target(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_set_render_target(device: Any, tex: Any, zstencil: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_set_render_target_with_color_space(device: Any, tex: Any, zstencil: Any, space: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_set_cube_render_target(device: Any, cubetex: Any, side: int, zstencil: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_enable_framebuffer_srgb(device: Any, enable: bool) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_framebuffer_srgb_enabled(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_copy_texture(device: Any, dst: Any, src: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_copy_texture_region(device: Any, dst: Any, dst_x: int, dst_y: int, src: Any, src_x: int, src_y: int, src_w: int, src_h: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_stage_texture(device: Any, dst: Any, src: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_begin_frame(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_begin_scene(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_draw(device: Any, draw_mode: int, start_vert: int, num_verts: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_end_scene(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_load_swapchain(device: Any, swapchain: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_clear(device: Any, clear_flags: int, color: Any, depth: float, stencil: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_is_present_ready(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_present(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_flush(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_set_cull_mode(device: Any, mode: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_get_cull_mode(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_enable_blending(device: Any, enable: bool) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_enable_depth_test(device: Any, enable: bool) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_enable_stencil_test(device: Any, enable: bool) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_enable_stencil_write(device: Any, enable: bool) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_enable_color(device: Any, red: bool, green: bool, blue: bool, alpha: bool) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_blend_function(device: Any, src: int, dest: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_blend_function_separate(device: Any, src_c: int, dest_c: int, src_a: int, dest_a: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_blend_op(device: Any, op: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_depth_function(device: Any, test: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_stencil_function(device: Any, side: int, test: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_stencil_op(device: Any, side: int, fail: int, zfail: int, zpass: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_set_viewport(device: Any, x: int, y: int, width: int, height: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_get_viewport(device: Any, rect: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_set_scissor_rect(device: Any, rect: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_ortho(device: Any, left: float, right: float, top: float, bottom: float, znear: float, zfar: float) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_frustum(device: Any, left: float, right: float, top: float, bottom: float, znear: float, zfar: float) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_projection_push(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_projection_pop(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_debug_marker_begin(device: Any, markername: str, color: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_debug_marker_end(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_is_monitor_hdr(device: Any, monitor: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_shared_texture_available() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_nv12_available(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def device_p010_available(device: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def astrcmpi(str1: str, str2: str) -> int:
    """No description available."""
    ...

def wstrcmpi(str1: Any, str2: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def astrcmp_n(str1: str, str2: str, n: int) -> int:
    """No description available."""
    ...

def wstrcmp_n(str1: Any, str2: Any, n: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def astrcmpi_n(str1: str, str2: str, n: int) -> int:
    """No description available."""
    ...

def wstrcmpi_n(str1: Any, str2: Any, n: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def astrstri(str: str, find: str) -> str:
    """No description available."""
    ...

def wstrstri(str: Any, find: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def is_padding(ch: int) -> bool:
    """No description available."""
    ...

def strdepad(str: str) -> str:
    """No description available."""
    ...

def wcsdepad(str: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def strlist_split(str: str, split_ch: str, include_empty: bool) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def strlist_free(strlist: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_init_copy_strref(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_copy(dst: Any, array: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_copy_strref(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def size_min(a: int, b: int) -> int:
    """No description available."""
    ...

def dstr_ncopy(dst: Any, array: str, len: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_ncopy_dstr(dst: Any, str: Any, len: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_cat_dstr(dst: Any, str: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_cat_strref(dst: Any, str: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_ncat(dst: Any, array: str, len: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_ncat_dstr(dst: Any, str: Any, len: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_insert(dst: Any, idx: Any, array: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_insert_dstr(dst: Any, idx: Any, str: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_insert_ch(dst: Any, idx: Any, ch: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_remove(dst: Any, idx: Any, count: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_printf(dst: Any, format: str, *args: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_catf(dst: Any, format: str, *args: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_vprintf(dst: Any, format: str, args: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_vcatf(dst: Any, format: str, args: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_safe_printf(dst: Any, format: str, val1: str, val2: str, val3: str, val4: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_replace(str: Any, find: str, replace: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_depad(str: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_left(dst: Any, str: Any, pos: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_mid(dst: Any, str: Any, start: Any, count: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_right(dst: Any, str: Any, pos: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_from_mbs(dst: Any, mbstr: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_to_mbs(str: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def dstr_to_wcs(str: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def dstr_from_wcs(dst: Any, wstr: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_to_upper(str: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_to_lower(str: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_init(dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_init_move(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_init_move_array(dst: Any, str: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_init_copy(dst: Any, src: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_init_copy_dstr(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_free(dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_array_free(array: Any, count: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_move(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_move_array(dst: Any, str: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_copy_dstr(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_resize(dst: Any, num: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_reserve(dst: Any, num: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_is_empty(str: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def dstr_cat(dst: Any, array: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_cat_ch(dst: Any, ch: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dstr_find_i(str: Any, find: str) -> str:  # noqa: ANN401
    """No description available."""
    ...

def dstr_find(str: Any, find: str) -> str:  # noqa: ANN401
    """No description available."""
    ...

def dstr_cmp(str1: Any, str2: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def dstr_cmpi(str1: Any, str2: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def dstr_ncmp(str1: Any, str2: str, n: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def dstr_ncmpi(str1: Any, str2: str, n: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def dstr_end(str: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def dstr_ensure_capacity(dst: Any, new_size: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_free(ep: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_getfunc(ep: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ep_getstruct(ep: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ep_getsampler(ep: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ep_getparam(ep: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ep_getannotation(param: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ep_getfunc_strref(ep: Any, ref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ep_getstruct_strref(ep: Any, ref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ep_getsampler_strref(ep: Any, ref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ep_getparam_strref(ep: Any, ref: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_struct_var(ep: Any, var: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_struct(ep: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_param_annotation_var(ep: Any, var: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_annotations(ep: Any, annotations: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_param_annotations(ep: Any, param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_pass_command_call(ep: Any, call: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_pass_command(ep: Any, pass_: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_pass(ep: Any, pass_: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_technique(ep: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_sampler_state_item(ep: Any, eps: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_sampler_state(ep: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_check_for_keyword(ep: Any, keyword: str, val: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_func_param(ep: Any, func: Any, var: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_func_params(ep: Any, func: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_process_struct_dep(ep: Any, func: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_process_func_dep(ep: Any, func: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_process_sampler_dep(ep: Any, func: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_process_param_dep(ep: Any, func: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_func_contents(ep: Any, func: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_function(ep: Any, type: str, name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_param_array(ep: Any, param: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_param_assign_texture(ep: Any, param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_param_assign_string(ep: Any, param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_param_assign_intfloat(ep: Any, param: Any, is_float: bool) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_param_assign_bool(ep: Any, param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_param_assign_intfloat_array(ep: Any, param: Any, is_float: bool) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_param_assignment_val(ep: Any, param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_param_assign(ep: Any, param: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_param(ep: Any, type: str, name: str, is_property: bool, is_const: bool, is_uniform: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_get_var_specifiers(ep: Any, is_property: Any, is_const: Any, is_uniform: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def report_invalid_func_keyword(ep: Any, name: str, val: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_parse_other(ep: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_compile(ep: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_preprocessor_name() -> str:
    """No description available."""
    ...

def ep_parse(ep: Any, effect: Any, effect_string: str, file: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_write_param(shader: Any, param: Any, used_params: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_write_func_param_deps(ep: Any, shader: Any, func: Any, used_params: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_write_sampler(shader: Any, sampler: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_write_func_sampler_deps(ep: Any, shader: Any, func: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_write_var(shader: Any, var: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_write_struct(shader: Any, st: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_write_func_struct_deps(ep: Any, shader: Any, func: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_write_func(ep: Any, shader: Any, func: Any, used_params: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_write_func_func_deps(ep: Any, shader: Any, func: Any, used_params: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_write_main_params(ep: Any, shader: Any, param_str: Any, func: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_write_main(ep: Any, shader: Any, func: Any, call_str: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_reset_written(ep: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_makeshaderstring(ep: Any, shader: Any, shader_call: Any, used_params: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_compile_annotations(ep_annotations: Any, gsp_annotations: Any, ep: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_compile_param_annotations(ep_param_input: Any, gs_effect_input: Any, ep: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_compile_param(ep: Any, idx: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_compile_pass_shaderparams(ep: Any, pass_params: Any, used_params: Any, shader: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_compile_pass_shader(ep: Any, tech: Any, pass_: Any, pass_in: Any, pass_idx: int, type: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_compile_pass(ep: Any, tech: Any, tech_in: Any, idx: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_compile_technique(ep: Any, idx: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_var_init(epv: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_var_free(epv: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_param_init(epp: Any, type: str, name: str, is_property: bool, is_const: bool, is_uniform: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_param_free(epp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_struct_mapped(eps: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ep_struct_init(eps: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_struct_free(eps: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_sampler_init(eps: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_sampler_free(eps: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_pass_init(epp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_pass_free(epp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_technique_init(ept: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_technique_free(ept: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_func_init(epf: Any, ret_type: str, name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_func_free(epf: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ep_init(ep: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_actually_destroy(effect: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_destroy(effect: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_get_technique(effect: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_get_current_technique(effect: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_loop(effect: Any, name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_technique_begin(tech: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_technique_end(tech: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def reset_params(shaderparams: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def upload_shader_params(pass_params: Any, changed_only: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def upload_parameters(effect: Any, changed_only: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_update_params(effect: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_technique_begin_pass(tech: Any, idx: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_technique_begin_pass_by_name(tech: Any, name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def clear_tex_params(in_params: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_technique_end_pass(tech: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_get_num_params(effect: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_get_param_by_idx(effect: Any, param: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_get_param_by_name(effect: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_param_get_num_annotations(param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_param_get_annotation_by_idx(param: Any, annotation: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_param_get_annotation_by_name(param: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_technique_get_pass_by_idx(technique: Any, pass_: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_technique_get_pass_by_name(technique: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_get_viewproj_matrix(effect: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_get_world_matrix(effect: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_get_param_info(param: Any, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def effect_setval_inline(param: Any, data: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def effect_getval_inline(param: Any, data: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def effect_getdefaultval_inline(param: Any, data: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_set_bool(param: Any, val: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_set_float(param: Any, val: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_set_int(param: Any, val: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_set_matrix4(param: Any, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_set_vec2(param: Any, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_set_vec3(param: Any, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_set_vec4(param: Any, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_set_color(param: Any, argb: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_set_texture(param: Any, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_set_texture_srgb(param: Any, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_set_val(param: Any, val: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_get_val(param: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_get_val_size(param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_get_default_val(param: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_get_default_val_size(param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_set_default(param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_set_next_sampler(param: Any, sampler: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def effect_param_init(param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def effect_param_free(param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def effect_param_parse_property(param: Any, property: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def effect_pass_init(pass_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def effect_pass_free(pass_: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def effect_technique_init(t: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def effect_technique_free(t: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def effect_init(effect: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def effect_free(effect: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def file_input_read(file: Any, data: Any, size: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def file_input_seek(file: Any, offset: int, seek_type: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def file_input_get_pos(file: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def file_input_serializer_init(s: Any, path: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def file_input_serializer_free(s: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def file_output_serializer_init(s: Any, path: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def file_output_serializer_init_safe(s: Any, path: str, temp_ext: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def file_output_serializer_free(s: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def min_uint32(a: int, b: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def compress_uyvx_to_i420(input: Any, in_linesize: int, start_y: int, end_y: int, output: Any, out_linesize: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def compress_uyvx_to_nv12(input: Any, in_linesize: int, start_y: int, end_y: int, output: Any, out_linesize: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def convert_uyvx_to_i444(input: Any, in_linesize: int, start_y: int, end_y: int, output: Any, out_linesize: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def decompress_420(input: Any, in_linesize: Any, start_y: int, end_y: int, output: Any, out_linesize: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def decompress_nv12(input: Any, in_linesize: Any, start_y: int, end_y: int, output: Any, out_linesize: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def decompress_422(input: Any, in_linesize: int, start_y: int, end_y: int, output: Any, out_linesize: int, leading_lum: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def media_frames_per_second_to_frame_interval(fps: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def media_frames_per_second_to_fps(fps: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def media_frames_per_second_is_valid(fps: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ffmpeg_image_open_decoder_context(info: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ffmpeg_image_free(info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ffmpeg_image_init(info: Any, file: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ffmpeg_image_copy_data_straight(info: Any, frame: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_dst_position(w: Any, h: Any, x: Any, y: Any, orient: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def ffmpeg_image_orient(info: Any, in_data: Any, orient: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ffmpeg_image_reformat_frame(info: Any, frame: Any, alpha_mode: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ffmpeg_image_decode(info: Any, alpha_mode: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_init_image_deps() -> None:
    """No description available."""
    ...

def gs_free_image_deps() -> None:
    """No description available."""
    ...

def convert_format(format: int) -> int:
    """No description available."""
    ...

def gs_create_texture_file_data(file: str, format: Any, cx_out: Any, cy_out: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_create_texture_file_data2(file: str, alpha_mode: int, format: Any, cx_out: Any, cy_out: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_create_texture_file_data3(file: str, alpha_mode: int, format: Any, cx_out: Any, cy_out: Any, space: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def load_graphics_imports(exports: Any, module: Any, module_name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_obj_valid(obj: Any, f: str, name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_valid(f: str) -> bool:
    """No description available."""
    ...

def gs_enum_adapters(callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def graphics_init_immediate_vb(graphics: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def graphics_init_sprite_vbs(graphics: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def graphics_init(graphics: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_create(pgraphics: Any, module: str, adapter: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_destroy(graphics: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_enter_context(graphics: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_leave_context() -> None:
    """No description available."""
    ...

def gs_get_context() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_get_device_obj() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_get_device_name() -> str:
    """No description available."""
    ...

def gs_get_driver_version() -> str:
    """No description available."""
    ...

def gs_get_renderer() -> str:
    """No description available."""
    ...

def gs_get_gpu_dmem() -> int:
    """No description available."""
    ...

def gs_get_gpu_smem() -> int:
    """No description available."""
    ...

def gs_get_device_type() -> int:
    """No description available."""
    ...

def top_matrix(graphics: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_matrix_push() -> None:
    """No description available."""
    ...

def gs_matrix_pop() -> None:
    """No description available."""
    ...

def gs_matrix_identity() -> None:
    """No description available."""
    ...

def gs_matrix_transpose() -> None:
    """No description available."""
    ...

def gs_matrix_set(matrix: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_matrix_get(dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_matrix_mul(matrix: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_matrix_rotquat(rot: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_matrix_rotaa(rot: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_matrix_translate(pos: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_matrix_scale(scale: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_matrix_rotaa4f(x: float, y: float, z: float, angle: float) -> None:
    """No description available."""
    ...

def gs_matrix_translate3f(x: float, y: float, z: float) -> None:
    """No description available."""
    ...

def gs_matrix_scale3f(x: float, y: float, z: float) -> None:
    """No description available."""
    ...

def reset_immediate_arrays(graphics: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_render_start(b_new: bool) -> None:
    """No description available."""
    ...

def min_size(a: Any, b: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_render_stop(mode: int) -> None:
    """No description available."""
    ...

def gs_render_save() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_vertex2f(x: float, y: float) -> None:
    """No description available."""
    ...

def gs_vertex3f(x: float, y: float, z: float) -> None:
    """No description available."""
    ...

def gs_normal3f(x: float, y: float, z: float) -> None:
    """No description available."""
    ...

def validvertsize(graphics: Any, num: int, name: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_color(color: int) -> None:
    """No description available."""
    ...

def gs_texcoord(x: float, y: float, unit: int) -> None:
    """No description available."""
    ...

def gs_vertex2v(v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_vertex3v(v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_normal3v(v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_color4v(v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_texcoord2v(v: Any, unit: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_get_input() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_get_effect() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def find_cached_effect(filename: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_create_from_file(file: str, error_string: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_effect_create(effect_string: str, filename: str, error_string: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_vertexshader_create_from_file(file: str, error_string: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_pixelshader_create_from_file(file: str, error_string: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_texture_create_from_file(file: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def assign_sprite_rect(start: Any, end: Any, size: float, flip: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def assign_sprite_uv(start: Any, end: Any, flip: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def build_sprite(data: Any, fcx: float, fcy: float, start_u: float, end_u: float, start_v: float, end_v: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def build_sprite_norm(data: Any, fcx: float, fcy: float, flip: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def build_subsprite_norm(data: Any, fsub_x: float, fsub_y: float, fsub_cx: float, fsub_cy: float, fcx: float, fcy: float, flip: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def build_sprite_rect(data: Any, tex: Any, fcx: float, fcy: float, flip: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_draw_quadf(tex: Any, flip: int, width: float, height: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_draw_sprite(tex: Any, flip: int, width: int, height: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_draw_sprite_subregion(tex: Any, flip: int, sub_x: int, sub_y: int, sub_cx: int, sub_cy: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_draw_cube_backdrop(cubetex: Any, rot: Any, left: float, right: float, top: float, bottom: float, znear: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_reset_viewport() -> None:
    """No description available."""
    ...

def gs_set_2d_mode() -> None:
    """No description available."""
    ...

def gs_set_3d_mode(fovy: float, znear: float, zvar: float) -> None:
    """No description available."""
    ...

def gs_viewport_push() -> None:
    """No description available."""
    ...

def gs_viewport_pop() -> None:
    """No description available."""
    ...

def gs_texture_set_image(tex: Any, data: Any, linesize: int, flip: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_cubetexture_set_image(cubetex: Any, side: int, data: Any, linesize: int, invert: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_perspective(angle: float, aspect: float, near: float, far: float) -> None:
    """No description available."""
    ...

def gs_blend_state_push() -> None:
    """No description available."""
    ...

def gs_blend_state_pop() -> None:
    """No description available."""
    ...

def gs_reset_blend_state() -> None:
    """No description available."""
    ...

def gs_swapchain_create(data: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_resize(x: int, y: int) -> None:
    """No description available."""
    ...

def gs_update_color_space() -> None:
    """No description available."""
    ...

def gs_get_size(x: Any, y: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_get_width() -> int:
    """No description available."""
    ...

def gs_get_height() -> int:
    """No description available."""
    ...

def is_pow2(size: int) -> bool:
    """No description available."""
    ...

def gs_texture_create(width: int, height: int, color_format: int, levels: int, data: Any, flags: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_cubetexture_create(size: int, color_format: int, levels: int, data: Any, flags: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_voltexture_create(width: int, height: int, depth: int, color_format: int, levels: int, data: Any, flags: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_zstencil_create(width: int, height: int, format: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_stagesurface_create(width: int, height: int, color_format: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_samplerstate_create(info: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_vertexshader_create(shader: str, file: str, error_string: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_pixelshader_create(shader: str, file: str, error_string: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_vertexbuffer_create(data: Any, flags: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_indexbuffer_create(type: int, indices: Any, num: int, flags: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_timer_create() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_timer_range_create() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_get_texture_type(texture: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_load_vertexbuffer(vertbuffer: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_load_indexbuffer(indexbuffer: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_load_texture(tex: Any, unit: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_load_samplerstate(samplerstate: Any, unit: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_load_vertexshader(vertshader: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_load_pixelshader(pixelshader: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_load_default_samplerstate(b_3d: bool, unit: int) -> None:
    """No description available."""
    ...

def gs_get_vertex_shader() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_get_pixel_shader() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_get_color_space() -> int:
    """No description available."""
    ...

def gs_get_render_target() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_get_zstencil_target() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_set_render_target(tex: Any, zstencil: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_set_render_target_with_color_space(tex: Any, zstencil: Any, space: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_set_cube_render_target(cubetex: Any, side: int, zstencil: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_enable_framebuffer_srgb(enable: bool) -> None:
    """No description available."""
    ...

def gs_framebuffer_srgb_enabled() -> bool:
    """No description available."""
    ...

def gs_get_linear_srgb() -> bool:
    """No description available."""
    ...

def gs_set_linear_srgb(linear_srgb: bool) -> bool:
    """No description available."""
    ...

def gs_copy_texture(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_copy_texture_region(dst: Any, dst_x: int, dst_y: int, src: Any, src_x: int, src_y: int, src_w: int, src_h: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_stage_texture(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_begin_frame() -> None:
    """No description available."""
    ...

def gs_begin_scene() -> None:
    """No description available."""
    ...

def gs_draw(draw_mode: int, start_vert: int, num_verts: int) -> None:
    """No description available."""
    ...

def gs_end_scene() -> None:
    """No description available."""
    ...

def gs_load_swapchain(swapchain: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_clear(clear_flags: int, color: Any, depth: float, stencil: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_is_present_ready() -> bool:
    """No description available."""
    ...

def gs_present() -> None:
    """No description available."""
    ...

def gs_flush() -> None:
    """No description available."""
    ...

def gs_set_cull_mode(mode: int) -> None:
    """No description available."""
    ...

def gs_get_cull_mode() -> int:
    """No description available."""
    ...

def gs_enable_blending(enable: bool) -> None:
    """No description available."""
    ...

def gs_enable_depth_test(enable: bool) -> None:
    """No description available."""
    ...

def gs_enable_stencil_test(enable: bool) -> None:
    """No description available."""
    ...

def gs_enable_stencil_write(enable: bool) -> None:
    """No description available."""
    ...

def gs_enable_color(red: bool, green: bool, blue: bool, alpha: bool) -> None:
    """No description available."""
    ...

def gs_blend_function(src: int, dest: int) -> None:
    """No description available."""
    ...

def gs_blend_function_separate(src_c: int, dest_c: int, src_a: int, dest_a: int) -> None:
    """No description available."""
    ...

def gs_blend_op(op: int) -> None:
    """No description available."""
    ...

def gs_depth_function(test: int) -> None:
    """No description available."""
    ...

def gs_stencil_function(side: int, test: int) -> None:
    """No description available."""
    ...

def gs_stencil_op(side: int, fail: int, zfail: int, zpass: int) -> None:
    """No description available."""
    ...

def gs_set_viewport(x: int, y: int, width: int, height: int) -> None:
    """No description available."""
    ...

def gs_get_viewport(rect: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_set_scissor_rect(rect: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_ortho(left: float, right: float, top: float, bottom: float, znear: float, zfar: float) -> None:
    """No description available."""
    ...

def gs_frustum(left: float, right: float, top: float, bottom: float, znear: float, zfar: float) -> None:
    """No description available."""
    ...

def gs_projection_push() -> None:
    """No description available."""
    ...

def gs_projection_pop() -> None:
    """No description available."""
    ...

def gs_swapchain_destroy(swapchain: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_destroy(shader: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_get_num_params(shader: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_get_param_by_idx(shader: Any, param: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_get_param_by_name(shader: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_get_viewproj_matrix(shader: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_get_world_matrix(shader: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_get_param_info(param: Any, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_set_bool(param: Any, val: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_set_float(param: Any, val: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_set_int(param: Any, val: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_set_matrix3(param: Any, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_set_matrix4(param: Any, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_set_vec2(param: Any, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_set_vec3(param: Any, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_set_vec4(param: Any, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_set_texture(param: Any, val: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_set_val(param: Any, val: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_set_default(param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_shader_set_next_sampler(param: Any, sampler: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_texture_destroy(tex: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_texture_get_width(tex: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_texture_get_height(tex: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_texture_get_color_format(tex: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_texture_map(tex: Any, ptr: Any, linesize: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_texture_unmap(tex: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_texture_is_rect(tex: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_texture_get_obj(tex: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_cubetexture_destroy(cubetex: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_cubetexture_get_size(cubetex: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_cubetexture_get_color_format(cubetex: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_voltexture_destroy(voltex: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_voltexture_get_width(voltex: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_voltexture_get_height(voltex: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_voltexture_get_depth(voltex: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_voltexture_get_color_format(voltex: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_stagesurface_destroy(stagesurf: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_stagesurface_get_width(stagesurf: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_stagesurface_get_height(stagesurf: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_stagesurface_get_color_format(stagesurf: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_stagesurface_map(stagesurf: Any, data: Any, linesize: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_stagesurface_unmap(stagesurf: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_zstencil_destroy(zstencil: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_samplerstate_destroy(samplerstate: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_vertexbuffer_destroy(vertbuffer: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_vertexbuffer_flush(vertbuffer: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_vertexbuffer_flush_direct(vertbuffer: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_vertexbuffer_get_data(vertbuffer: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_indexbuffer_destroy(indexbuffer: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_indexbuffer_flush(indexbuffer: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_indexbuffer_flush_direct(indexbuffer: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_indexbuffer_get_data(indexbuffer: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_indexbuffer_get_num_indices(indexbuffer: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_indexbuffer_get_type(indexbuffer: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gs_timer_destroy(timer: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_timer_begin(timer: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_timer_end(timer: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_timer_get_data(timer: Any, ticks: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_timer_range_destroy(range: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_timer_range_begin(range: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_timer_range_end(range: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_timer_range_get_data(range: Any, disjoint: Any, frequency: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_nv12_available() -> bool:
    """No description available."""
    ...

def gs_p010_available() -> bool:
    """No description available."""
    ...

def gs_is_monitor_hdr(monitor: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_debug_marker_begin(color: Any, markername: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_debug_marker_begin_format(color: Any, format: str, *args: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_debug_marker_end() -> None:
    """No description available."""
    ...

def gs_texture_create_nv12(tex_y: Any, tex_uv: Any, width: int, height: int, flags: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_texture_create_p010(tex_y: Any, tex_uv: Any, width: int, height: int, flags: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_get_adapter_count() -> int:
    """No description available."""
    ...

def gs_vbdata_create() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_vbdata_destroy(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_texrender_create(format: int, zsformat: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_texrender_destroy(texrender: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_texrender_begin(texrender: Any, cx: int, cy: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_texrender_begin_with_color_space(texrender: Any, cx: int, cy: int, space: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_texrender_end(texrender: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_texrender_reset(texrender: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_texrender_get_texture(texrender: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_texrender_get_format(texrender: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_get_format_bpp(format: int) -> int:
    """No description available."""
    ...

def gs_is_compressed_format(format: int) -> bool:
    """No description available."""
    ...

def gs_is_srgb_format(format: int) -> bool:
    """No description available."""
    ...

def gs_generalize_format(format: int) -> int:
    """No description available."""
    ...

def gs_get_format_from_space(space: int) -> int:
    """No description available."""
    ...

def gs_get_total_levels(width: int, height: int, depth: int) -> int:
    """No description available."""
    ...

def half_from_float(f: float) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def half_from_bits(u: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def bi_def_bitmap_create(width: int, height: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def bi_def_bitmap_set_opaque(bitmap: Any, opaque: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bi_def_bitmap_test_opaque(bitmap: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def bi_def_bitmap_get_buffer(bitmap: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def bi_def_bitmap_destroy(bitmap: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def bi_def_bitmap_modified(bitmap: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_full_decoded_gif_size(image: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def alloc_mem(image: Any, mem_usage: Any, size: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def init_animated_gif(image: Any, path: str, mem_usage: Any, alpha_mode: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file_init_internal(image: Any, file: str, mem_usage: Any, space: Any, alpha_mode: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file_init(image: Any, file: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file_free(image: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file2_init(if2: Any, file: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file3_init(if3: Any, file: str, alpha_mode: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file4_init(if4: Any, file: str, alpha_mode: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file_init_texture(image: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_time(image: Any, i: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def calculate_new_frame(image: Any, elapsed_time_ns: int, loops: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def decode_new_frame(image: Any, new_frame: int, alpha_mode: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file_tick_internal(image: Any, elapsed_time_ns: int, alpha_mode: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file_tick(image: Any, elapsed_time_ns: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file2_tick(if2: Any, elapsed_time_ns: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file3_tick(if3: Any, elapsed_time_ns: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file4_tick(if4: Any, elapsed_time_ns: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file_update_texture_internal(image: Any, alpha_mode: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file_update_texture(image: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file2_update_texture(if2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file3_update_texture(if3: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file4_update_texture(if4: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file2_free(if2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file2_init_texture(if2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file3_free(if3: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file3_init_texture(if3: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file4_free(if4: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_image_file4_init_texture(if4: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def input_getbuttonstate(input: Any, button: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def strref_cmp(str1: Any, str2: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def strref_cmpi(str1: Any, str2: str) -> int:  # noqa: ANN401
    """No description available."""
    ...

def strref_cmp_strref(str1: Any, str2: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def strref_cmpi_strref(str1: Any, str2: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def valid_int_str(str: str, n: int) -> bool:
    """No description available."""
    ...

def valid_float_str(str: str, n: int) -> bool:
    """No description available."""
    ...

def error_data_add(data: Any, file: str, row: int, column: int, msg: str, level: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def error_data_buildstring(ed: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def get_char_token_type(ch: str) -> int:
    """No description available."""
    ...

def lexer_getbasetoken(lex: Any, token: Any, iws: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def lexer_getstroffset(lex: Any, str: str, row: Any, col: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def strref_clear(dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def strref_set(dst: Any, array: str, len: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def strref_copy(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def strref_add(dst: Any, t: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def strref_is_empty(str: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def valid_int_strref(str: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def valid_float_strref(str: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def is_whitespace(ch: str) -> bool:
    """No description available."""
    ...

def is_newline(ch: str) -> bool:
    """No description available."""
    ...

def is_space_or_tab(ch: str) -> bool:
    """No description available."""
    ...

def is_newline_pair(ch1: str, ch2: str) -> bool:
    """No description available."""
    ...

def newline_size(array: str) -> int:
    """No description available."""
    ...

def base_token_clear(t: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def base_token_copy(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def error_item_init(ei: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def error_item_free(ei: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def error_item_array_free(array: Any, num: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def error_data_init(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def error_data_free(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def error_data_item(ed: Any, idx: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def error_data_type_count(ed: Any, type: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def error_data_has_errors(ed: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def lexer_init(lex: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def lexer_free(lex: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def lexer_start(lex: Any, text: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def lexer_start_move(lex: Any, text: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def lexer_reset(lex: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gif_initialise_sprite(gif: Any, width: int, height: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gif_initialise_frame(gif: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gif_initialise_frame_extensions(gif: Any, frame: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gif_skip_frame_extensions(gif: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gif_interlaced_line(height: int, y: int) -> int:
    """No description available."""
    ...

def gif_init_LZW(gif: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gif_next_LZW(gif: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def gif_next_code(gif: Any, code_size: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def gif_create(gif: Any, bitmap_callbacks: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gif_initialise(gif: Any, size: int, data: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gif_decode_frame(gif: Any, frame: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gif_finalise(gif: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def success_(stat: Any, func: str, call: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def close_float(f1: float, f2: float, precision: float) -> bool:
    """No description available."""
    ...

def polar_to_cart(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def cart_to_polar(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def norm_to_polar(dst: Any, norm: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def polar_to_norm(dst: Any, polar: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calc_torquef(val1: float, val2: float, torque: float, min_adjust: float, t: float) -> float:
    """No description available."""
    ...

def calc_torque(dst: Any, v1: Any, v2: Any, torque: float, min_adjust: float, t: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def rand_float(positive_only: int) -> float:
    """No description available."""
    ...

def get_percentage(start: float, end: float, mid: float) -> float:
    """No description available."""
    ...

def get_percentagei(start: int, end: int, mid: int) -> float:
    """No description available."""
    ...

def matrix3_from_quat(dst: Any, q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_from_axisang(dst: Any, aa: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_from_matrix4(dst: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_mul(dst: Any, m1: Any, m2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_rotate(dst: Any, m: Any, q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_rotate_aa(dst: Any, m: Any, aa: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_scale(dst: Any, m: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_transpose(dst: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_inv(dst: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_mirror(dst: Any, m: Any, p: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_mirrorv(dst: Any, m: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_copy(dst: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_identity(dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_translate(dst: Any, m: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_translate3f(dst: Any, m: Any, x: float, y: float, z: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_rotate_aa4f(dst: Any, m: Any, x: float, y: float, z: float, rot: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix3_scale3f(dst: Any, m: Any, x: float, y: float, z: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_from_matrix3(dst: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_from_quat(dst: Any, q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_from_axisang(dst: Any, aa: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_mul(dst: Any, m1: Any, m2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_mul_4x3_only(dst: Any, m1: Any, m2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_3x3_submatrix(dst: Any, m: Any, i: int, j: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_3x3_determinant(m: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_determinant(m: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_translate3v(dst: Any, m: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_translate4v(dst: Any, m: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_rotate(dst: Any, m: Any, q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_rotate_aa(dst: Any, m: Any, aa: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_scale(dst: Any, m: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_translate3v_i(dst: Any, v: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_translate4v_i(dst: Any, v: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_rotate_i(dst: Any, q: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_rotate_aa_i(dst: Any, aa: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_scale_i(dst: Any, v: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_inv(dst: Any, m: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_transpose(dst: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_copy(dst: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_identity(dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_translate3f(dst: Any, m: Any, x: float, y: float, z: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_rotate_aa4f(dst: Any, m: Any, x: float, y: float, z: float, rot: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def matrix4_scale3f(dst: Any, m: Any, x: float, y: float, z: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def init_size(job: Any, in_filename: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def init_input(job: Any, in_filename: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def init_output(job: Any, out_filename: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def media_remux_job_create(job: Any, in_filename: str, out_filename: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def process_packet(pkt: Any, in_stream: Any, out_stream: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def process_packets(job: Any, callback: Any, data: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def media_remux_job_process(job: Any, callback: Any, data: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def media_remux_job_destroy(job: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def deobfuscate_str(str: str, val: int) -> None:
    """No description available."""
    ...

def ms_get_obfuscated_func(module: Any, str: str, val: int) -> Any:  # noqa: ANN401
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

def obs_frontend_set_callbacks_internal(callbacks: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def callbacks_valid_(func_name: str) -> bool:
    """No description available."""
    ...

def convert_string_list(strings: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_get_main_window() -> Any:  # noqa: ANN401
    """SWIG."""
    ...

def obs_frontend_get_main_window_handle() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_get_system_tray() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_get_scene_names() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_get_scenes(sources: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_get_current_scene() -> obs_source_t:
    """No description available."""
    ...

def obs_frontend_set_current_scene(scene: obs_source_t) -> None:
    """No description available."""
    ...

def obs_frontend_get_transitions(sources: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_get_current_transition() -> obs_source_t:
    """No description available."""
    ...

def obs_frontend_set_current_transition(transition: obs_source_t) -> None:
    """No description available."""
    ...

def obs_frontend_get_transition_duration() -> int:
    """No description available."""
    ...

def obs_frontend_set_transition_duration(duration: int) -> None:
    """No description available."""
    ...

def obs_frontend_release_tbar() -> None:
    """No description available."""
    ...

def obs_frontend_get_tbar_position() -> int:
    """No description available."""
    ...

def obs_frontend_set_tbar_position(position: int) -> None:
    """No description available."""
    ...

def obs_frontend_get_scene_collections() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_get_current_scene_collection() -> str:
    """No description available."""
    ...

def obs_frontend_set_current_scene_collection(collection: str) -> None:
    """No description available."""
    ...

def obs_frontend_add_scene_collection(name: str) -> bool:
    """No description available."""
    ...

def obs_frontend_get_profiles() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_get_current_profile() -> str:
    """No description available."""
    ...

def obs_frontend_get_current_profile_path() -> str:
    """No description available."""
    ...

def obs_frontend_set_current_profile(profile: str) -> None:
    """No description available."""
    ...

def obs_frontend_create_profile(name: str) -> None:
    """No description available."""
    ...

def obs_frontend_duplicate_profile(name: str) -> None:
    """No description available."""
    ...

def obs_frontend_delete_profile(profile: str) -> None:
    """No description available."""
    ...

def obs_frontend_streaming_start() -> None:
    """SWIG."""
    ...

def obs_frontend_streaming_stop() -> None:
    """No description available."""
    ...

def obs_frontend_streaming_active() -> bool:
    """No description available."""
    ...

def obs_frontend_recording_start() -> None:
    """No description available."""
    ...

def obs_frontend_recording_stop() -> None:
    """No description available."""
    ...

def obs_frontend_recording_active() -> bool:
    """No description available."""
    ...

def obs_frontend_recording_pause(pause: bool) -> None:
    """No description available."""
    ...

def obs_frontend_recording_paused() -> bool:
    """No description available."""
    ...

def obs_frontend_recording_split_file() -> bool:
    """No description available."""
    ...

def obs_frontend_recording_add_chapter(name: str) -> bool:
    """No description available."""
    ...

def obs_frontend_replay_buffer_start() -> None:
    """No description available."""
    ...

def obs_frontend_replay_buffer_save() -> None:
    """No description available."""
    ...

def obs_frontend_replay_buffer_stop() -> None:
    """No description available."""
    ...

def obs_frontend_replay_buffer_active() -> bool:
    """No description available."""
    ...

def obs_frontend_add_tools_menu_qaction(name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_add_tools_menu_item(name: str, callback: Any, private_data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_add_dock_by_id(id: str, title: str, widget: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_remove_dock(id: str) -> None:
    """No description available."""
    ...

def obs_frontend_add_custom_qdock(id: str, dock: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_add_event_callback(callback: Any, private_data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_remove_event_callback(callback: Any, private_data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_get_streaming_output() -> obs_output_t:
    """No description available."""
    ...

def obs_frontend_get_recording_output() -> obs_output_t:
    """No description available."""
    ...

def obs_frontend_get_replay_buffer_output() -> obs_output_t:
    """No description available."""
    ...

def obs_frontend_get_profile_config() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_get_app_config() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_get_user_config() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_get_global_config() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_open_projector(type: str, monitor: int, geometry: str, name: str) -> None:
    """No description available."""
    ...

def obs_frontend_save() -> None:
    """No description available."""
    ...

def obs_frontend_defer_save_begin() -> None:
    """No description available."""
    ...

def obs_frontend_defer_save_end() -> None:
    """No description available."""
    ...

def obs_frontend_add_save_callback(callback: Any, private_data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_remove_save_callback(callback: Any, private_data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_add_preload_callback(callback: Any, private_data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_remove_preload_callback(callback: Any, private_data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_push_ui_translation(translate: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_pop_ui_translation() -> None:
    """No description available."""
    ...

def obs_frontend_get_streaming_service() -> obs_service_t:
    """No description available."""
    ...

def obs_frontend_set_streaming_service(service: obs_service_t) -> None:
    """No description available."""
    ...

def obs_frontend_save_streaming_service() -> None:
    """No description available."""
    ...

def obs_frontend_preview_program_mode_active() -> bool:
    """No description available."""
    ...

def obs_frontend_set_preview_program_mode(enable: bool) -> None:
    """No description available."""
    ...

def obs_frontend_preview_program_trigger_transition() -> None:
    """No description available."""
    ...

def obs_frontend_preview_enabled() -> bool:
    """No description available."""
    ...

def obs_frontend_set_preview_enabled(enable: bool) -> None:
    """No description available."""
    ...

def obs_frontend_get_current_preview_scene() -> obs_source_t:
    """No description available."""
    ...

def obs_frontend_set_current_preview_scene(scene: obs_source_t) -> None:
    """No description available."""
    ...

def obs_frontend_take_screenshot() -> None:
    """No description available."""
    ...

def obs_frontend_take_source_screenshot(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_frontend_get_virtualcam_output() -> obs_output_t:
    """No description available."""
    ...

def obs_frontend_start_virtualcam() -> None:
    """No description available."""
    ...

def obs_frontend_stop_virtualcam() -> None:
    """No description available."""
    ...

def obs_frontend_virtualcam_active() -> bool:
    """No description available."""
    ...

def obs_frontend_reset_video() -> None:
    """No description available."""
    ...

def obs_frontend_open_source_properties(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_frontend_open_source_filters(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_frontend_open_source_interaction(source: obs_source_t) -> None:
    """No description available."""
    ...

def obs_frontend_open_sceneitem_edit_transform(item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_frontend_get_current_record_output_path() -> str:
    """No description available."""
    ...

def obs_frontend_get_locale_string(string: str) -> str:
    """No description available."""
    ...

def obs_frontend_is_theme_dark() -> bool:
    """No description available."""
    ...

def obs_frontend_get_last_recording() -> str:
    """No description available."""
    ...

def obs_frontend_get_last_screenshot() -> str:
    """No description available."""
    ...

def obs_frontend_get_last_replay() -> str:
    """No description available."""
    ...

def obs_frontend_add_undo_redo_action(name: str, undo: Any, redo: Any, undo_data: str, redo_data: str, repeatable: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_get_canvases(canvas_list: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_add_canvas(name: str, ovi: Any, flags: int) -> obs_canvas_t:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_remove_canvas(canvas: obs_canvas_t) -> bool:
    """No description available."""
    ...

def obs_frontend_copy_sceneitem(item: obs_sceneitem_t) -> None:
    """No description available."""
    ...

def obs_frontend_can_paste_sceneitem(duplicate: bool) -> bool:
    """No description available."""
    ...

def obs_frontend_paste_sceneitem(scene: obs_scene_t, duplicate: bool) -> None:
    """No description available."""
    ...

def obs_frontend_source_list_free(source_list: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def obs_frontend_canvas_list_free(canvas_list: Any) -> None:  # noqa: ANN401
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

def os_process_pipe_create_internal(bin: str, argv: Any, type: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_process_pipe_create(cmd_line: str, type: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_process_pipe_create2(args: Any, type: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_process_pipe_destroy(pp: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_process_pipe_read(pp: Any, data: Any, len: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_process_pipe_read_err(pp: Any, data: Any, len: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_process_pipe_write(pp: Any, data: Any, len: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def create_pipe(input: Any, output: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def create_process(cmd_line: str, stdin_handle: Any, stdout_handle: Any, stderr_handle: Any, process: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def add_backslashes(str: Any, count: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_process_args_create(executable: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_process_args_add_arg(args: Any, arg: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_process_args_add_argf(args: Any, format: str, *args: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_process_args_get_argc(args: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_process_args_get_argv(args: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_process_args_destroy(args: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def plane_from_tri(dst: Any, v1: Any, v2: Any, v3: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def plane_transform(dst: Any, p: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def plane_transform3x4(dst: Any, p: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def plane_intersection_ray(p: Any, orig: Any, dir: Any, t: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def plane_intersection_line(p: Any, v1: Any, v2: Any, t: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def plane_tri_inside(p: Any, v1: Any, v2: Any, v3: Any, precision: float) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def plane_line_inside(p: Any, v1: Any, v2: Any, precision: float) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def plane_copy(dst: Any, p: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def plane_set(dst: Any, dir: Any, dist: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def plane_setf(dst: Any, a: float, b: float, c: float, d: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def plane_close(p1: Any, p2: Any, precision: float) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def plane_coplanar(p1: Any, p2: Any, precision: float) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def os_gettime_ns() -> int:
    """No description available."""
    ...

def os_get_path_internal(dst: str, size: int, name: str, domainMask: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_get_path_ptr_internal(name: str, domainMask: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def os_get_config_path(dst: str, size: int, name: str) -> int:
    """No description available."""
    ...

def os_get_config_path_ptr(name: str) -> str:
    """No description available."""
    ...

def os_get_program_data_path(dst: str, size: int, name: str) -> int:
    """No description available."""
    ...

def os_get_program_data_path_ptr(name: str) -> str:
    """No description available."""
    ...

def os_get_executable_path_ptr(name: str) -> str:
    """No description available."""
    ...

def add_time_value(dst: Any, a: Any, b: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_time_info(cpu_time: Any, sys_time: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def os_cpu_usage_info_start() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_cpu_usage_info_query(info: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def os_cpu_usage_info_destroy(info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_request_high_performance(reason: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_end_high_performance(token: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_inhibit_sleep_create(reason: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_inhibit_sleep_set_active(info: Any, active: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def os_inhibit_sleep_destroy(info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_get_emulation_status() -> bool:
    """No description available."""
    ...

def os_get_cores_internal() -> None:
    """No description available."""
    ...

def os_get_physical_cores() -> int:
    """No description available."""
    ...

def os_get_logical_cores() -> int:
    """No description available."""
    ...

def os_get_sys_memory_usage_internal(vmstat: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def os_get_sys_free_size() -> int:
    """No description available."""
    ...

def os_get_free_space(path: str) -> int:
    """No description available."""
    ...

def os_get_free_disk_space(dir: str) -> int:
    """No description available."""
    ...

def os_get_sys_total_size_internal() -> None:
    """No description available."""
    ...

def os_get_sys_total_size() -> int:
    """No description available."""
    ...

def os_get_proc_memory_usage_internal(taskinfo: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def os_get_proc_memory_usage(usage: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def os_get_proc_resident_size() -> int:
    """No description available."""
    ...

def os_get_proc_virtual_size() -> int:
    """No description available."""
    ...

def dbus_sleep_info_destroy(info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dbus_sleep_info_create() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def dbus_inhibit_sleep(info: Any, reason: str, active: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def new_request(info: Any, out_token: Any, out_path: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def unsubscribe_from_request(info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def remove_inhibit_data(info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def response_received(bus: Any, sender_name: str, object_path: str, interface_name: str, signal_name: str, parameters: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def inhibited_cb(source_object: Any, result: Any, user_data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def do_inhibit(info: Any, reason: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def uninhibited_cb(source_object: Any, result: Any, user_data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def do_uninhibit(info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def portal_inhibit_info_destroy(info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def portal_inhibit_info_create() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def portal_inhibit(info: Any, reason: str, active: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_dlopen(path: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_dlsym(module: Any, func: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_dlclose(module: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_is_obs_plugin(path: str) -> bool:
    """No description available."""
    ...

def os_sleepto_ns(time_target: int) -> bool:
    """No description available."""
    ...

def os_sleepto_ns_fast(time_target: int) -> bool:
    """No description available."""
    ...

def os_sleep_ms(duration: int) -> None:
    """No description available."""
    ...

def os_file_exists(path: str) -> bool:
    """No description available."""
    ...

def os_get_abs_path(path: str, abspath: str, size: int) -> int:
    """No description available."""
    ...

def os_get_abs_path_ptr(path: str) -> str:
    """No description available."""
    ...

def os_opendir(path: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def is_dir(path: str) -> bool:
    """No description available."""
    ...

def os_readdir(dir: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_closedir(dir: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_glob(pattern: str, flags: int, pglob: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_globfree(pglob: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_unlink(path: str) -> int:
    """No description available."""
    ...

def os_rmdir(path: str) -> int:
    """No description available."""
    ...

def os_mkdir(path: str) -> int:
    """No description available."""
    ...

def os_rename(old_path: str, new_path: str) -> int:
    """No description available."""
    ...

def os_safe_replace(target: str, from_: str, backup: str) -> int:
    """No description available."""
    ...

def os_copyfile(file_path_in: str, file_path_out: str) -> int:
    """No description available."""
    ...

def os_getcwd(path: str, size: int) -> str:
    """No description available."""
    ...

def os_chdir(path: str) -> int:
    """No description available."""
    ...

def reset_screensaver(info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def screensaver_thread(param: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_breakpoint() -> None:
    """No description available."""
    ...

def os_oom() -> None:
    """No description available."""
    ...

def os_generate_uuid() -> str:
    """No description available."""
    ...

def get_clockfreq() -> int:
    """No description available."""
    ...

def get_winver() -> int:
    """No description available."""
    ...

def has_obs_export(base: Any, nt_headers: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def make_globent(ent: Any, wfd: Any, pattern: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def DllMain(hinst_dll: Any, reason: Any, reserved: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def initialize_version_functions() -> bool:
    """No description available."""
    ...

def get_dll_ver(lib: Any, ver_info: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def is_64_bit_windows() -> bool:
    """No description available."""
    ...

def is_arm64_windows() -> bool:
    """No description available."""
    ...

def get_reg_dword(hkey: Any, sub_key: Any, value_name: Any, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def rtl_get_ver(ver: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_reg_sz(key: Any, val: Any, buf: Any, size: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_reg_ver(ver: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def version_higher(cur: Any, new: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def use_higher_ver(cur: Any, new: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_win_ver(info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_win_ver_int() -> int:
    """No description available."""
    ...

def num_logical_cores(mask: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_wfopen(path: Any, mode: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_fopen(path: str, mode: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_fgetsize(file: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_fseeki64(file: Any, offset: int, origin: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_ftelli64(file: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_fread_mbs(file: Any, pstr: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_fread_utf8(file: Any, pstr: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_quick_read_mbs_file(path: str) -> str:
    """No description available."""
    ...

def os_quick_read_utf8_file(path: str) -> str:
    """No description available."""
    ...

def os_quick_write_mbs_file(path: str, str: str, len: int) -> bool:
    """No description available."""
    ...

def os_quick_write_utf8_file(path: str, str: str, len: int, marker: bool) -> bool:
    """No description available."""
    ...

def os_quick_write_utf8_file_safe(path: str, str: str, len: int, marker: bool, temp_ext: str, backup_ext: str) -> bool:
    """No description available."""
    ...

def os_get_file_size(path: str) -> int:
    """No description available."""
    ...

def os_mbs_to_wcs(str: str, len: int, dst: Any, dst_size: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_utf8_to_wcs(str: str, len: int, dst: Any, dst_size: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_wcs_to_mbs(str: Any, len: int, dst: str, dst_size: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_wcs_to_utf8(str: Any, len: int, dst: str, dst_size: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_mbs_to_wcs_ptr(str: str, len: int, pstr: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_utf8_to_wcs_ptr(str: str, len: int, pstr: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_wcs_to_mbs_ptr(str: Any, len: int, pstr: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_wcs_to_utf8_ptr(str: Any, len: int, pstr: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_utf8_to_mbs_ptr(str: str, len: int, pstr: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_mbs_to_utf8_ptr(str: str, len: int, pstr: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def to_locale(str: str) -> None:
    """No description available."""
    ...

def from_locale(buffer: str) -> None:
    """No description available."""
    ...

def os_strtod(str: str) -> float:
    """No description available."""
    ...

def os_dtostr(value: float, dst: str, size: int) -> int:
    """No description available."""
    ...

def recursive_mkdir(path: str) -> int:
    """No description available."""
    ...

def os_mkdirs(dir: str) -> int:
    """No description available."""
    ...

def os_get_path_extension(path: str) -> str:
    """No description available."""
    ...

def valid_string(str: str) -> bool:
    """No description available."""
    ...

def replace_text(str: Any, pos: int, len: int, new_text: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def erase_ch(str: Any, pos: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_generate_formatted_filename(extension: str, space: bool, format: str) -> str:
    """No description available."""
    ...

def init_timespec_offset() -> None:
    """No description available."""
    ...

def os_nstime_to_timespec(timestamp: int, storage: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def proc_info_free(pi: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def getproc(handler: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def proc_handler_create() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def proc_handler_destroy(handler: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def proc_handler_add(handler: Any, decl_string: str, proc: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def proc_handler_call(handler: Any, name: str, params: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def diff_ns_to_usec(prev: int, next: int) -> int:
    """No description available."""
    ...

def update_max_probes(map: Any, val: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def migrate_old_entries(map: Any, limit_items: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def grow_hashmap(map: Any, usec: int, count: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def add_hashmap_entry(map: Any, usec: int, count: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def init_hashmap(map: Any, size: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def init_entry(entry: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_child(parent: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def merge_call(entry: Any, call: Any, prev_call: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profiler_stop() -> None:
    """No description available."""
    ...

def profile_reenable_thread() -> None:
    """No description available."""
    ...

def lock_root() -> bool:
    """No description available."""
    ...

def get_root_entry(name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def profile_register_root(name: str, expected_time_between_calls: int) -> None:
    """No description available."""
    ...

def free_call_context(context: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def merge_context(context: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profile_start(name: str) -> None:
    """No description available."""
    ...

def profile_end(name: str) -> None:
    """No description available."""
    ...

def profiler_time_entry_compare(first: Any, second: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def copy_map_to_array(map: Any, entry_buffer: Any, min_: Any, max_: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def make_indent_string(indent_buffer: Any, indent: int, active: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gather_stats(expected_time_between_calls: int, entries: Any, calls: int, percentile99: Any, median: Any, percent_within_bounds: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profile_print_entry(entry: Any, indent_buffer: Any, output_buffer: Any, indent: int, active: int, parent_calls: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gather_stats_between(entries: Any, calls: int, lower_bound: int, upper_bound: int, min_: int, max_: int, median: Any, percent: Any, lower: Any, higher: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profile_print_entry_expected(entry: Any, indent_buffer: Any, output_buffer: Any, indent: int, active: int, parent_calls: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profile_print_func(intro: str, print: Any, snap: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profiler_print(snap: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profiler_print_time_between_calls(snap: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def free_call_children(call: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def free_hashmap(map: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def free_profile_entry(entry: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profiler_free() -> None:
    """No description available."""
    ...

def profiler_name_store_create() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def profiler_name_store_free(store: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profile_store_name(store: Any, format: str, *args: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def add_entry_to_snapshot(entry: Any, s_entry: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def sort_snapshot_entry(entry: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profile_snapshot_create() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def free_snapshot_entry(entry: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profile_snapshot_free(snap: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def entry_dump_csv(buffer: Any, parent: Any, entry: Any, func: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_dump(snap: Any, func: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def dump_csv_fwrite(data: Any, buffer: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_dump_csv(snap: Any, filename: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def dump_csv_gzwrite(data: Any, buffer: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_dump_csv_gz(snap: Any, filename: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_num_roots(snap: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_enumerate_roots(snap: Any, func: Any, context: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_filter_roots(snap: Any, func: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_num_children(entry: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_enumerate_children(entry: Any, func: Any, context: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_entry_name(entry: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_entry_times(entry: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_entry_overall_count(entry: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_entry_min_time(entry: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_entry_max_time(entry: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_entry_times_between_calls(entry: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_entry_expected_time_between_calls(entry: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_entry_min_time_between_calls(entry: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_entry_max_time_between_calls(entry: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def profiler_snapshot_entry_overall_between_calls_count(entry: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def profiler_start() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_output_info(c: Any, i: Any, eol: int, userdata: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_channels_to_obs_speakers(channels: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_to_obs_audio_format(format: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_channel_map(layout: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def process_byte(p: Any, frames: int, channels: int, vol: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def process_s16(p: Any, frames: int, channels: int, vol: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def process_s32(p: Any, frames: int, channels: int, vol: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def process_float(p: Any, frames: int, channels: int, vol: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def process_volume(monitor: Any, vol: float, resample_data: Any, resample_frames: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def do_stream_write(param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_server_info(c: Any, i: Any, userdata: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_sink_info(c: Any, i: Any, eol: int, userdata: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_stop_playback(monitor: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_default_devices(c: Any, i: Any, userdata: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_context_state_changed(c: Any, userdata: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_properties() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_init_context() -> None:
    """No description available."""
    ...

def pulseaudio_context_ready() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_init() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_unref() -> None:
    """No description available."""
    ...

def pulseaudio_lock() -> None:
    """No description available."""
    ...

def pulseaudio_unlock() -> None:
    """No description available."""
    ...

def pulseaudio_wait() -> None:
    """No description available."""
    ...

def pulseaudio_signal(wait_for_accept: int) -> None:
    """No description available."""
    ...

def pulseaudio_accept() -> None:
    """No description available."""
    ...

def pulseaudio_get_source_info_list(cb: Any, userdata: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_get_source_info(cb: Any, name: str, userdata: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_get_sink_info_list(cb: Any, userdata: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_get_sink_info(cb: Any, name: str, userdata: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_get_server_info(cb: Any, userdata: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_stream_new(name: str, ss: Any, map: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_connect_playback(s: Any, name: str, attr: Any, flags: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_write_callback(p: Any, cb: Any, userdata: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def pulseaudio_set_underflow_callback(p: Any, cb: Any, userdata: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_vec3(v: Any, q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_mul(dst: Any, q1: Any, q2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_from_axisang(dst: Any, aa: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_from_matrix3(dst: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_from_matrix4(dst: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_get_dir(dst: Any, q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_set_look_dir(dst: Any, dir: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_log(dst: Any, q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_exp(dst: Any, q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_interpolate(dst: Any, q1: Any, q2: Any, t: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_get_tangent(dst: Any, prev: Any, q: Any, next: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_interpolate_cubic(dst: Any, q1: Any, q2: Any, m1: Any, m2: Any, t: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_identity(q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_set(dst: Any, x: float, y: float, z: float, w: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_copy(dst: Any, q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_add(dst: Any, q1: Any, q2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_sub(dst: Any, q1: Any, q2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_addf(dst: Any, q: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_subf(dst: Any, q: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_mulf(dst: Any, q: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_divf(dst: Any, q: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_dot(q1: Any, q2: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def quat_inv(dst: Any, q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_neg(dst: Any, q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_len(q: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def quat_dist(q1: Any, q2: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def quat_norm(dst: Any, q: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def quat_close(q1: Any, q2: Any, epsilon: float) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def s_read(s: Any, data: Any, size: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def s_write(s: Any, data: Any, size: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def serialize(s: Any, data: Any, len: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def serializer_seek(s: Any, offset: int, seek_type: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def serializer_get_pos(s: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def s_w8(s: Any, u8: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def s_wl16(s: Any, u16: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def s_wl24(s: Any, u24: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def s_wl32(s: Any, u32: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def s_wl64(s: Any, u64: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def s_wlf(s: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def s_wld(s: Any, d: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def s_wb16(s: Any, u16: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def s_wb24(s: Any, u24: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def s_wb32(s: Any, u32: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def s_wb64(s: Any, u64: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def s_wbf(s: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def s_wbd(s: Any, d: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_shader_param_type(type: str) -> int:
    """No description available."""
    ...

def get_sample_filter(filter: str) -> int:
    """No description available."""
    ...

def get_address_mode(mode: str) -> int:
    """No description available."""
    ...

def shader_sampler_convert(ss: Any, info: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_sampler_state_item(sp: Any, ss: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_sampler_state(sp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_struct_var(sp: Any, var: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_struct(sp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def sp_check_for_keyword(sp: Any, keyword: str, val: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_func_param(sp: Any, var: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_func_params(sp: Any, func: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_function(sp: Any, type: str, name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_param_array(sp: Any, param: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_param_assign_intfloat(sp: Any, param: Any, is_float: bool) -> int:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_param_assign_float_array(sp: Any, param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_param_assignment_val(sp: Any, param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_param_assign(sp: Any, param: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_param(sp: Any, type: str, name: str, is_const: bool, is_uniform: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def sp_get_var_specifiers(sp: Any, is_const: Any, is_uniform: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def sp_parse_other(sp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def shader_parse(sp: Any, shader: str, file: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def shader_var_init(sv: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def shader_var_init_param(sv: Any, type: str, name: str, is_uniform: bool, is_const: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def shader_var_free(sv: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def shader_sampler_init(ss: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def shader_sampler_free(ss: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def shader_struct_init(ss: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def shader_struct_free(ss: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def shader_func_init(sf: Any, return_type: str, name: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def shader_func_free(sf: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def shader_parser_init(sp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def shader_parser_free(sp: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def shader_parser_geterrors(sp: Any) -> str:  # noqa: ANN401
    """No description available."""
    ...

def shader_parser_getparam(sp: Any, param_name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def shader_parser_getstruct(sp: Any, struct_name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def shader_parser_getsampler(sp: Any, sampler_name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def shader_parser_getfunc(sp: Any, func_name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def signal_info_create(info: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def signal_info_destroy(si: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def signal_get_callback_idx(si: Any, callback: Any, data: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def getsignal(handler: Any, name: str, p_last: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def signal_handler_create() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def signal_handler_actually_destroy(handler: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def signal_handler_destroy(handler: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def signal_handler_add(handler: Any, signal_decl: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def signal_handler_connect_internal(handler: Any, signal: str, callback: Any, data: Any, keep_ref: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def signal_handler_connect_ref(handler: Any, signal: str, callback: Any, data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def getsignal_locked(handler: Any, name: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def signal_handler_signal(handler: Any, signal: str, params: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def signal_handler_add_array(handler: Any, signal_decls: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ucirclebuf_init(buf: Any, capacity: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ucirclebuf_free(buf: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ucirclebuf_push(buf: Any, val: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def frame_sample_create() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def frame_sample_destroy(sample: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def source_samples_create(key: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def source_samples_destroy(sample: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def entry_create(key: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def entry_destroy(entry: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def reset_gpu_timers() -> None:
    """No description available."""
    ...

def profiler_shutdown() -> None:
    """No description available."""
    ...

def source_profiler_enable(enable: bool) -> None:
    """No description available."""
    ...

def source_profiler_gpu_enable(enable: bool) -> None:
    """No description available."""
    ...

def is_async_video_source(source: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def task_delete_source(key: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calculate_tick(ent: Any, result: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calculate_render(ent: Any, result: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def calculate_fps(frames: Any, avg: Any, best: Any, worst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def source_profiler_fill_result(source: obs_source_t, result: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def source_profiler_get_result(source: obs_source_t) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def gs_srgb_nonlinear_to_linear(u: float) -> float:
    """No description available."""
    ...

def gs_srgb_linear_to_nonlinear(u: float) -> float:
    """No description available."""
    ...

def gs_u8_to_float(u: int) -> float:
    """No description available."""
    ...

def gs_u8x4_to_float4(f: Any, u: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_float_to_u8(f: float) -> int:
    """No description available."""
    ...

def gs_premultiply_float4(f: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_float3_to_u8x3(u: Any, f: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_float4_to_u8x4(u: Any, f: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_float3_srgb_nonlinear_to_linear(f: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_float3_srgb_linear_to_nonlinear(f: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_premultiply_xyza(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_premultiply_xyza_srgb(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_premultiply_xyza_restrict(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_premultiply_xyza_srgb_restrict(dst: Any, src: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_premultiply_xyza_loop(data: Any, texel_count: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_premultiply_xyza_srgb_loop(data: Any, texel_count: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_premultiply_xyza_loop_restrict(dst: Any, src: Any, texel_count: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def gs_premultiply_xyza_srgb_loop_restrict(dst: Any, src: Any, texel_count: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def HRError(str: str, hr: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ScopeProfiler(name: str) -> None:
    """No description available."""
    ...

def Stop() -> None:
    """No description available."""
    ...

def on_load(settings: obs_data_t) -> None:
    """No description available."""
    ...

def on_preload(settings: obs_data_t) -> None:
    """No description available."""
    ...

def on_save(settings: obs_data_t) -> None:
    """No description available."""
    ...

def on_event(event: int) -> None:
    """No description available."""
    ...

def tiny_tubular_task_thread(param: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_task_queue_create() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def os_task_queue_queue_task(tq: Any, task: Any, param: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def wait_for_thread(data: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def stop_thread(unused: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_task_queue_destroy(tq: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_task_queue_wait(tq: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def os_task_queue_inside(tq: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def text_item_destroy(item: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def lookup_getstringtoken(lex: Any, token: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def lookup_gettoken(lex: Any, str: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def lookup_goto_nextline(p: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def convert_string(str: str, len: int) -> str:
    """No description available."""
    ...

def lookup_addfiledata(lookup: Any, file_data: str) -> None:  # noqa: ANN401
    """No description available."""
    ...

def lookup_getstring(lookup_val: str, out: Any, lookup: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def text_lookup_create(path: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def text_lookup_add(lookup: Any, path: str) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def text_lookup_destroy(lookup: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def text_lookup_getstr(lookup: Any, lookup_val: str, out: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def texrender_resetbuffer(texrender: Any, cx: int, cy: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def os_event_init(event: Any, type: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_event_destroy(event: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_event_wait(event: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def add_ms_to_ts(ts: Any, milliseconds: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_event_timedwait(event: Any, milliseconds: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_event_try(event: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_event_signal(event: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_event_reset(event: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_sem_init(sem: Any, value: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_sem_destroy(sem: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_sem_post(sem: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_sem_wait(sem: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_set_thread_name(name: str) -> None:
    """No description available."""
    ...

def os_atomic_inc_long(val: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_atomic_dec_long(val: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_atomic_store_long(ptr: Any, val: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_atomic_set_long(ptr: Any, val: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_atomic_exchange_long(ptr: Any, val: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_atomic_load_long(ptr: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def os_atomic_compare_swap_long(val: Any, old_val: int, new_val: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def os_atomic_compare_exchange_long(val: Any, old_val: Any, new_val: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def os_atomic_store_bool(ptr: Any, val: bool) -> None:  # noqa: ANN401
    """No description available."""
    ...

def os_atomic_set_bool(ptr: Any, val: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def os_atomic_exchange_bool(ptr: Any, val: bool) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def os_atomic_load_bool(ptr: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def pthread_mutex_init_value(mutex: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def pthread_mutex_init_recursive(mutex: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def wchar_forbidden(sym: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def utf8_forbidden(octet: int) -> int:
    """No description available."""
    ...

def utf8_to_wchar(in_: str, insize: int, out: Any, outsize: int, flags: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def wchar_to_utf8(in_: Any, insize: int, out: str, outsize: int, flags: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def util_add128(a: Any, b: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def util_lshift64_internal_32(a: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def util_lshift64_internal_64(a: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def util_mul64_64(a: int, b: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def util_div128_32(a: Any, b: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def util_mul_div64(num: int, mul: int, div: int) -> int:
    """No description available."""
    ...

def vec2_abs(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_floor(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_ceil(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_close(v1: Any, v2: Any, epsilon: float) -> int:  # noqa: ANN401
    """No description available."""
    ...

def vec2_norm(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_zero(dst: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_set(dst: Any, x: float, y: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_copy(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_add(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_sub(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_mul(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_div(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_addf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_subf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_mulf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_divf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_neg(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_dot(v1: Any, v2: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def vec2_len(v: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def vec2_dist(v1: Any, v2: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def vec2_minf(dst: Any, v: Any, val: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_min(dst: Any, v: Any, min_v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_maxf(dst: Any, v: Any, val: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec2_max(dst: Any, v: Any, max_v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_from_vec4(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_plane_dist(v: Any, p: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def vec3_rotate(dst: Any, v: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_transform(dst: Any, v: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_transform3x4(dst: Any, v: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_mirror(dst: Any, v: Any, p: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_mirrorv(dst: Any, v: Any, vec: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_rand(dst: Any, positive_only: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_zero(v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_set(dst: Any, x: float, y: float, z: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_copy(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_add(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_sub(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_mul(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_div(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_addf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_subf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_mulf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_divf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_dot(v1: Any, v2: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def vec3_cross(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_neg(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_len(v: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def vec3_dist(v1: Any, v2: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def vec3_norm(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_close(v1: Any, v2: Any, epsilon: float) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def vec3_min(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_minf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_max(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_maxf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_abs(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_floor(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec3_ceil(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_from_vec3(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_transform(dst: Any, v: Any, m: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_zero(v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_set(dst: Any, x: float, y: float, z: float, w: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_copy(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_add(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_sub(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_mul(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_div(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_addf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_subf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_mulf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_divf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_dot(v1: Any, v2: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def vec4_neg(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_len(v: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def vec4_dist(v1: Any, v2: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def vec4_norm(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_close(v1: Any, v2: Any, epsilon: float) -> int:  # noqa: ANN401
    """No description available."""
    ...

def vec4_min(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_minf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_max(dst: Any, v1: Any, v2: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_maxf(dst: Any, v: Any, f: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_abs(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_floor(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_ceil(dst: Any, v: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_to_rgba(src: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def vec4_to_bgra(src: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def vec4_from_rgba(dst: Any, rgba: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_from_bgra(dst: Any, bgra: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def vec4_from_rgba_srgb(dst: Any, rgba: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_format_from_fourcc(fourcc: int) -> int:
    """No description available."""
    ...

def align_size(size: Any, alignment: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def align_uint32(size: Any, alignment: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_frame_get_linesizes(linesize: int, format: int, width: int) -> None:
    """No description available."""
    ...

def video_frame_get_plane_heights(heights: int, format: int, height: int) -> None:
    """No description available."""
    ...

def video_frame_init(frame: Any, format: int, width: int, height: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_frame_copy(dst: Any, src: Any, format: int, cy: int) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_frame_free(frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_frame_create(format: int, width: int, height: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def video_frame_destroy(frame: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_input_free(input: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def scale_video_output(input: Any, data: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def video_output_cur_frame(video: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def video_thread(param: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def valid_video_params(info: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def init_cache(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_output_open(video: Any, info: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def video_output_close(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_get_input_idx(video: Any, callback: Any, param: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def match_range(a: int, b: int) -> bool:
    """No description available."""
    ...

def collapse_space(cs: int) -> int:
    """No description available."""
    ...

def match_space(a: int, b: int) -> bool:
    """No description available."""
    ...

def video_input_init(input: Any, video: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def reset_frames(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def get_const_root(video: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_root(video: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def video_output_connect(video: Any, conversion: Any, callback: Any, param: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def video_output_connect2(video: Any, conversion: Any, frame_rate_divisor: int, callback: Any, param: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def log_skipped(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_output_disconnect(video: Any, callback: Any, param: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_output_disconnect2(video: Any, callback: Any, param: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def video_output_active(video: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def video_output_get_info(video: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def video_output_lock_frame(video: Any, frame: Any, count: int, timestamp: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def video_output_unlock_frame(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_output_get_frame_time(video: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def video_output_stop(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_output_stopped(video: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def video_output_get_format(video: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def video_output_get_width(video: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def video_output_get_height(video: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def video_output_get_frame_rate(video: Any) -> float:  # noqa: ANN401
    """No description available."""
    ...

def video_output_get_skipped_frames(video: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def video_output_get_total_frames(video: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def video_output_inc_texture_encoders(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_output_dec_texture_encoders(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_output_inc_texture_frames(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_output_inc_texture_skipped_frames(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_output_create_with_frame_rate_divisor(video: Any, divisor: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def video_output_free_frame_rate_divisor(video: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def format_is_yuv(format: int) -> bool:
    """No description available."""
    ...

def get_video_format_name(format: int) -> str:
    """No description available."""
    ...

def get_video_colorspace_name(cs: int) -> str:
    """No description available."""
    ...

def resolve_video_range(format: int, range: int) -> int:
    """No description available."""
    ...

def get_video_range_name(format: int, range: int) -> str:
    """No description available."""
    ...

def video_format_get_parameters(color_space: int, range: int, matrix: float, min_range: float, max_range: float) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def video_format_get_parameters_for_format(color_space: int, range: int, format: int, matrix: float, min_range: float, max_range: float) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def initialize_matrix(Kb: Any, Kr: Any, bit_range_max: float, range_min: Any, range_max: Any, black_levels: Any, matrix: float) -> None:  # noqa: ANN401
    """No description available."""
    ...

def initialize_matrices() -> None:
    """No description available."""
    ...

def video_format_get_parameters_for_bpc(color_space: int, range: int, matrix: float, range_min: float, range_max: float, bpc: int) -> bool:
    """No description available."""
    ...

def get_ffmpeg_video_format(format: int) -> int:
    """No description available."""
    ...

def get_ffmpeg_scale_type(type: int) -> int:
    """No description available."""
    ...

def get_ffmpeg_coeffs(cs: int) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def get_ffmpeg_range_type(type: int) -> int:
    """No description available."""
    ...

def video_scaler_create(scaler_out: Any, dst: Any, src: Any, type: int) -> int:  # noqa: ANN401
    """No description available."""
    ...

def video_scaler_destroy(scaler: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def video_scaler_scale(scaler: Any, output: Any, out_linesize: Any, input: Any, in_linesize: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def get_device_info(cb: Any, data: Any, collection: Any, idx: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ACTUALLY_DEFINE_GUID(arg1: Any, arg2: Any, arg3: Any, arg4: Any, arg5: Any, arg6: Any, arg7: Any, arg8: Any, arg9: Any, arg10: Any, arg11: Any, arg12: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def process_audio_delay(monitor: Any, data: Any, frames: Any, ts: int, pad: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def convert_speaker_layout(layout: Any, channels: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def audio_monitor_init_wasapi(monitor: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def audio_monitor_free_for_reconnect(monitor: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def win_version_compare(dst: Any, src: Any) -> int:  # noqa: ANN401
    """No description available."""
    ...

def encode_dstr(str: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def decode_str(src: str) -> str:
    """No description available."""
    ...

def ms_build_window_strings(str: str, class_: Any, title: Any, exe: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def insert_preserved_val(p: obs_property_t, val: str, idx: int) -> None:
    """No description available."""
    ...

def ms_check_window_property_setting(ppts: obs_properties_t, p: obs_property_t, settings: obs_data_t, val: str, idx: int) -> bool:
    """No description available."""
    ...

def kernel32() -> Any:  # noqa: ANN401
    """No description available."""
    ...

def open_process(desired_access: Any, inherit_handle: bool, process_id: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ms_get_window_exe(name: Any, window: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ms_get_window_title(name: Any, hwnd: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def ms_get_window_class(class_: Any, hwnd: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def is_microsoft_internal_window_exe(exe: str) -> bool:
    """No description available."""
    ...

def add_window(p: obs_property_t, hwnd: Any, callback: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def IsWindowCloaked(window: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def check_window_valid(window: Any, mode: int) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ms_is_uwp_window(hwnd: Any) -> bool:  # noqa: ANN401
    """No description available."""
    ...

def ms_get_uwp_actual_window(parent: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def next_window(window: Any, mode: int, parent: Any, use_findwindowex: bool) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def first_window(mode: int, parent: Any, use_findwindowex: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ms_fill_window_list(p: obs_property_t, mode: int, callback: Any) -> None:  # noqa: ANN401
    """No description available."""
    ...

def window_rating(window: Any, priority: int, class_: str, title: str, exe: str, uwp_window: bool, generic_class: bool) -> int:  # noqa: ANN401
    """No description available."""
    ...

def is_generic_class(current_class: str) -> bool:
    """No description available."""
    ...

def is_uwp_class(window_class: str) -> bool:
    """No description available."""
    ...

def ms_find_window(mode: int, priority: int, class_: str, title: str, exe: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def enum_windows_proc(window: Any, lParam: Any) -> Any:  # noqa: ANN401
    """No description available."""
    ...

def ms_find_window_top_level(mode: int, priority: int, class_: str, title: str, exe: str) -> Any:  # noqa: ANN401
    """No description available."""
    ...
