from ..common.types import Inv
from .modbus_remote_control_config import ModbusRemoteControlAddressConfig
from .modbus_remote_control_config import ModbusRemoteControlFactory
from .modbus_remote_control_config import RemoteControlAddressSpec
from .modbus_remote_control_config import WorkMode

_NORMAL_WORK_MODE_MAP = {
    WorkMode.SELF_USE: 0,
    WorkMode.FEED_IN_FIRST: 1,
    WorkMode.BACK_UP: 2,
}

REMOTE_CONTROL_DESCRIPTION = ModbusRemoteControlFactory(
    addresses=[
        RemoteControlAddressSpec(
            input=ModbusRemoteControlAddressConfig(
                remote_enable=44000,
                timeout_set=44001,
                active_power=[44002],
                work_mode=41000,
                work_mode_map=_NORMAL_WORK_MODE_MAP,
                max_soc=41010,
                invbatpower=[11008],
                battery_soc=[11036],
                pwr_limit_bat_up=[44012],
                pv_voltages=[11000, 11003],
            ),
            models=Inv.H1_G1,
        ),
        RemoteControlAddressSpec(
            # H1 LAN doesn't support anything above 44003, or work mode / max soc
            holding=ModbusRemoteControlAddressConfig(
                remote_enable=44000,
                timeout_set=44001,
                active_power=[44002],
                work_mode=None,
                work_mode_map=None,
                max_soc=None,
                invbatpower=[31022],
                battery_soc=[31024],
                pwr_limit_bat_up=None,
                pv_voltages=[31000, 31003],
            ),
            models=Inv.H1_LAN,
        ),
        RemoteControlAddressSpec(
            holding=ModbusRemoteControlAddressConfig(
                remote_enable=44000,
                timeout_set=44001,
                active_power=[44002],
                work_mode=41000,
                work_mode_map=_NORMAL_WORK_MODE_MAP,
                max_soc=41010,
                invbatpower=[31022],
