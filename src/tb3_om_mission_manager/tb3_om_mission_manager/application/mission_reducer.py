from dataclasses import dataclass
from enum import Enum

from tb3_om_mission_manager.domain.mission_state import MissionState


class Effect(str, Enum):
    NONE = "NONE"
    SEND_NAV2_GOAL = "SEND_NAV2_GOAL"
    CANCEL_NAV2_GOAL = "CANCEL_NAV2_GOAL"
    SET_ADAS_MODE = "SET_ADAS_MODE"


@dataclass(frozen=True)
class Decision:
    accepted: bool
    message: str
    effect: Effect = Effect.NONE


@dataclass
class MissionSnapshot:
    mission_id: str
    state: MissionState
    message: str


class MissionReducer:
    def __init__(self, *, allow_replace_active: bool = False):
        self.allow_replace_active = allow_replace_active
        self.current = MissionSnapshot(
            mission_id="",
            state=MissionState.IDLE,
            message="ready",
        )

    def create_requested(self, *, mission_id: str) -> Decision:
        if self.current.state in (MissionState.PENDING, MissionState.ACTIVE, MissionState.CANCELING):
            if not self.allow_replace_active:
                return Decision(False, "mission already active")
        self.current = MissionSnapshot(
            mission_id=mission_id,
            state=MissionState.PENDING,
            message="goal pending",
        )
        return Decision(True, "goal pending", Effect.SEND_NAV2_GOAL)

    def nav2_unavailable(self):
        self.current.state = MissionState.REJECTED
        self.current.message = "Nav2 NavigateToPose action server unavailable"

    def nav2_goal_accepted(self) -> Effect:
        self.current.state = MissionState.ACTIVE
        self.current.message = "goal accepted"
        return Effect.SET_ADAS_MODE

    def nav2_goal_rejected(self):
        self.current.state = MissionState.REJECTED
        self.current.message = "goal rejected"

    def cancel_requested(self) -> Decision:
        if self.current.state not in (MissionState.PENDING, MissionState.ACTIVE):
            self.current.state = MissionState.IDLE
            self.current.message = "no active mission"
            self.current.mission_id = ""
            return Decision(True, "no active mission")
        self.current.state = MissionState.CANCELING
        self.current.message = "cancel requested"
        return Decision(True, "cancel requested", Effect.CANCEL_NAV2_GOAL)

    def result_received(self, *, succeeded: bool, canceled: bool = False):
        if canceled:
            self.current.state = MissionState.CANCELED
            self.current.message = "mission canceled"
        elif succeeded:
            self.current.state = MissionState.SUCCEEDED
            self.current.message = "mission succeeded"
        else:
            self.current.state = MissionState.FAILED
            self.current.message = "mission failed"

    def feedback_received(self):
        if self.current.state == MissionState.ACTIVE:
            self.current.message = "navigating"

    def status(self) -> MissionSnapshot:
        return MissionSnapshot(
            mission_id=self.current.mission_id,
            state=self.current.state,
            message=self.current.message,
        )
