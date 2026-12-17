"""Switch: pause lunches."""

from __future__ import annotations

from typing import Any

from homeassistant.components.switch import SwitchEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from . import LunchPlannerConfigEntry
from .entity import LunchPlannerEntity
from .permissions import async_check_admin


async def async_setup_entry(
    hass: HomeAssistant,
    entry: LunchPlannerConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    async_add_entities([PauseSwitch(entry.runtime_data, "pause")])


class PauseSwitch(LunchPlannerEntity, SwitchEntity):
    """On: no lunches from tomorrow, no draws, until it is switched off."""

    @property
    def is_on(self) -> bool:
        return self.planner.paused

    async def async_turn_on(self, **kwargs: Any) -> None:
        # Only admins pause; automations (no user) may as well.
        await async_check_admin(self.hass, self._context)
        self.planner.set_paused(True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await async_check_admin(self.hass, self._context)
        self.planner.set_paused(False)
