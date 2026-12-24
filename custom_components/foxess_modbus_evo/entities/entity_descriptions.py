        address=[
            ModbusAddressSpec(input=41000, models=Inv.H1_G1 | Inv.KH_PRE119),
            ModbusAddressSpec(holding=41000, models=Inv.H1_G1 | Inv.KH_PRE133 | Inv.KH_133),
        ],
        name="Work Mode",
        options_map={0: "Self Use", 1: "Feed-in First", 2: "Back-up"},
    )

    yield ModbusWorkModeSelectDescription(
        key="work_mode",
        address=[
            ModbusAddressSpec(holding=49203, models=Inv.H3_PRO_SET | Inv.H3_SMART | Inv.EVO_10_H),
        ],
        name="Work Mode",
        options_map={
            0: "Self Use",
            1: "Self Use",
            2: "Feed-in First",
            3: "Back-up",
            4: "Peak Shaving",
            255: "Remote Control",
        },
        write_map={
            "Self Use": 1,        # write 0 -> reads 1 (Self Use)
            "Feed-in First": 2,   # write 1 -> reads 2 (Feed-in First)
            "Back-up": 3,         # write 2 -> reads 3 (Back-up)
            "Peak Shaving": 4,    # write 4 -> reads 4 (Peak Shaving)
        },
    )

    yield ModbusWorkModeSelectDescription(
        key="work_mode",
        address=[
            ModbusAddressSpec(holding=41000, models=Inv.H1_G2_SET | Inv.H3_SET & ~Inv.AIO_H3_PRE101),
        ],
        name="Work Mode",
        options_map={0: "Self Use", 1: "Feed-in First", 2: "Back-up", 4: "Peak Shaving"},
    )

    # Sensors are a bit nicer to look at: keep for consistency with other numbers
    yield ModbusSensorDescription(
        key="max_charge_current",
        addresses=[
            ModbusAddressesSpec(input=[41007], models=Inv.H1_G1 | Inv.KH_PRE119),
            ModbusAddressesSpec(
                holding=[41007],
                models=Inv.H1_G1 | Inv.H1_G2_SET | Inv.H3_SET & ~Inv.AIO_H3_PRE101 | Inv.KH_PRE133 | Inv.KH_133,
            ),
            ModbusAddressesSpec(holding=[46607], models=Inv.H3_PRO_SET | Inv.H3_SMART | Inv.EVO_10_H),
        ],
        name="Max Charge Current",
        device_class=SensorDeviceClass.CURRENT,
        state_class=SensorStateClass.MEASUREMENT,
        native_unit_of_measurement="A",
        scale=0.1,
        validate=[Range(0, 50)],
    )
    yield ModbusNumberDescription(
        key="max_charge_current",
        address=[
            ModbusAddressSpec(input=41007, models=Inv.H1_G1 | Inv.KH_PRE119),
            ModbusAddressSpec(
                holding=41007,
                models=Inv.H1_G1 | Inv.H1_G2_SET | Inv.H3_SET & ~Inv.AIO_H3_PRE101 | Inv.KH_PRE133 | Inv.KH_133,
            ),
