from enum import Enum


class MissionState(str, Enum):
    IDLE = "IDLE"
    PENDING = "PENDING"
    ACTIVE = "ACTIVE"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    CANCELING = "CANCELING"
    CANCELED = "CANCELED"
    REJECTED = "REJECTED"


TERMINAL_STATES = {
    MissionState.SUCCEEDED,
    MissionState.FAILED,
    MissionState.CANCELED,
    MissionState.REJECTED,
}
