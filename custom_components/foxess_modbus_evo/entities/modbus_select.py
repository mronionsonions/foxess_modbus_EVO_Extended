        self._address = address
        self.entity_id = self._get_entity_id(Platform.SELECT)
        if entity_description.write_map is not None:
            self._attr_options = list(entity_description.write_map.keys())
        else:
            seen: set[str] = set()
            self._attr_options = [v for v in entity_description.options_map.values() if not (v in seen or seen.add(v))]
# type: ignore[func-returns-value]
    @property
    def current_option(self) -> str | None:
        entity_description = cast(ModbusSelectDescription, self.entity_description)
        value = self._controller.read(self._address, signed=False)
        if value is None:
            return None
        if not self._validate(entity_description.validate, value):
            return None

        selected = entity_description.options_map.get(value)
        if selected is None:
            _LOGGER.warning(
                "Select option (%s) for address (%s) is not valid. Valid values: (%s)",
                value,
                self._address,
                entity_description.options_map,
            )
        return selected

    async def async_select_option(self, option: str) -> None:
        entity_description = cast(ModbusSelectDescription, self.entity_description)
        if entity_description.write_map is not None:
            value = entity_description.write_map.get(option)
            # Cache the expected read-back value so the UI shows the correct state immediately
            cache_as = next((k for k, v in entity_description.options_map.items() if v == option), value)
        else:
            value = next(
                (k for k, v in entity_description.options_map.items() if v == option),
                None,
            )
            cache_as = value
        if value is None:
            _LOGGER.warning(
                "Failed to write unknown value '%s' to register '%s' with address %s. Valid values: %s",
                option,
                self.name,
                self._address,
                list(entity_description.options_map.values()),
            )
            return

        await self._controller.write_register(self._address, value,cache_as=cache_as)

    @property
    def addresses(self) -> list[int]:
        return [self._address]
