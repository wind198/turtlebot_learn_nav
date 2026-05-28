from dataclasses import dataclass
from enum import Enum

from tb3_om_cmd_mux.domain.modes import Mode, Source, parse_mode
from tb3_om_cmd_mux.domain.twist_policy import CommandPolicy


class Effect(str, Enum):
    NONE = "NONE"
    FORWARD_TELEOP = "FORWARD_TELEOP"
    FORWARD_NAV2 = "FORWARD_NAV2"
    PUBLISH_ZERO = "PUBLISH_ZERO"


@dataclass(frozen=True)
class ModeResult:
    success: bool
    message: str
    effect: Effect


@dataclass
class CmdMuxState:
    mode: Mode
    teleop_seen_sec: float | None = None
    nav2_seen_sec: float | None = None
    active_source: Source | None = None


class CmdMuxReducer:
    def __init__(self, *, default_mode: str, command_timeout_sec: float):
        mode = parse_mode(default_mode) or Mode.MANUAL
        self.state = CmdMuxState(mode=mode)
        self.policy = CommandPolicy(command_timeout_sec=command_timeout_sec)

    def set_mode(self, value: str) -> ModeResult:
        mode = parse_mode(value)
        if mode is None:
            return ModeResult(False, f"invalid mode: {value}", Effect.NONE)
        self.state.mode = mode
        self.state.active_source = None
        effect = Effect.PUBLISH_ZERO if mode == Mode.E_STOP else Effect.NONE
        return ModeResult(True, f"mode={mode.value}", effect)

    def current_mode(self) -> str:
        return self.state.mode.value

    def on_command(self, *, source: Source, now_sec: float) -> Effect:
        if source == Source.TELEOP:
            self.state.teleop_seen_sec = now_sec
        if source == Source.NAV2:
            self.state.nav2_seen_sec = now_sec

        if self.state.mode == Mode.E_STOP:
            self.state.active_source = None
            return Effect.PUBLISH_ZERO
        if self.state.mode == Mode.MANUAL and source == Source.TELEOP:
            self.state.active_source = Source.TELEOP
            return Effect.FORWARD_TELEOP
        if self.state.mode == Mode.ADAS and source == Source.NAV2:
            self.state.active_source = Source.NAV2
            return Effect.FORWARD_NAV2
        return Effect.NONE

    def on_timer(self, *, now_sec: float) -> Effect:
        if self.state.mode == Mode.E_STOP:
            return Effect.PUBLISH_ZERO
        if self.state.active_source == Source.TELEOP:
            if self.policy.is_stale(now_sec=now_sec, last_seen_sec=self.state.teleop_seen_sec):
                self.state.active_source = None
                return Effect.PUBLISH_ZERO
        if self.state.active_source == Source.NAV2:
            if self.policy.is_stale(now_sec=now_sec, last_seen_sec=self.state.nav2_seen_sec):
                self.state.active_source = None
                return Effect.PUBLISH_ZERO
        return Effect.NONE
