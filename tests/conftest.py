"""Test bootstrap that injects a mock obspython module when OBS_TEST_MODE is enabled."""

from __future__ import annotations

import os
import sys
from unittest.mock import MagicMock

if os.environ.get("OBS_TEST_MODE"):
    obspython_mock = MagicMock(name="obspython")
    sys.modules["obspython"] = obspython_mock
