"""The device every entity of this integration belongs to.

One place, because sensors, the button and the calendar must all land on the
*same* device entry — and because the device is named per source/account
here, several devices can exist: one per configured account, plus at most
one tracking-codes device.
"""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers.device_registry import DeviceEntryType
from homeassistant.helpers.entity import DeviceInfo

from .const import CONF_SOURCE, DOMAIN, SOURCE_ACCOUNT, SOURCE_TRACKING

CONFIGURATION_URL = "https://www.ppl.cz"

ATTRIBUTION = "Data provided by PPL CZ"


def build_device_info(entry: ConfigEntry) -> DeviceInfo:
    """Return the DeviceInfo shared by every entity of this hub.

    The account is left out of the name: every Home Assistant user can read
    it in friendly names and entity ids, not just admins.
    """
    if entry.data.get(CONF_SOURCE, SOURCE_ACCOUNT) == SOURCE_TRACKING:
        name = "PPL CZ (tracking codes)"
    else:
        name = "PPL CZ account"
    return DeviceInfo(
        identifiers={(DOMAIN, entry.entry_id)},
        name=name,
        manufacturer="PPL CZ",
        entry_type=DeviceEntryType.SERVICE,
        configuration_url=CONFIGURATION_URL,
    )
