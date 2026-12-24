"""Modbus controller"""

import logging
import re
import threading
import time
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime
from datetime import timedelta
from enum import Enum
from typing import Any
from typing import Iterable
from typing import Iterator

from homeassistant.components.logbook import async_log_entry
from homeassistant.core import HomeAssistant
from homeassistant.helpers import issue_registry
from homeassistant.helpers.event import async_track_time_interval
from homeassistant.helpers.issue_registry import IssueSeverity

from .client.modbus_client import ModbusClient
from .client.modbus_client import ModbusClientFailedError
from .common.entity_controller import EntityController
from .common.entity_controller import EntityRemoteControlManager
from .common.entity_controller import ModbusControllerEntity
from .common.exceptions import AutoconnectFailedError
from .common.exceptions import UnsupportedInverterError
from .common.types import RegisterPollType
from .common.types import RegisterType
from .common.unload_controller import UnloadController
from .const import DOMAIN
from .const import ENTITY_ID_PREFIX
from .const import FRIENDLY_NAME
from .const import INVERTER_MODEL
from .const import MAX_READ
from .inverter_profiles import INVERTER_PROFILES
from .inverter_profiles import InverterModelConnectionTypeProfile
from .remote_control_manager import RemoteControlManager
from .vendor.pymodbus import ConnectionException
from .vendor.pymodbus import ExceptionResponse
from .vendor.pymodbus import ModbusExceptions

_LOGGER = logging.getLogger(__name__)

# How many failed polls before we mark sensors as Unavailable
_NUM_FAILED_POLLS_FOR_DISCONNECTION = 5

_MODEL_START_ADDRESS = 30000
_MODEL_LENGTH = 15

_INT16_MIN = -32768
_UINT16_MAX = 65535
