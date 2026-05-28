from enum import Enum


class Mode(str, Enum):
    MANUAL = "MANUAL"
    ADAS = "ADAS"
    E_STOP = "E_STOP"


class Source(str, Enum):
    TELEOP = "TELEOP"
    NAV2 = "NAV2"


VALID_MODE_VALUES = {mode.value for mode in Mode}


def parse_mode(value: str) -> Mode | None:
    normalized = value.upper()
    if normalized not in VALID_MODE_VALUES:
        return None
    return Mode(normalized)
