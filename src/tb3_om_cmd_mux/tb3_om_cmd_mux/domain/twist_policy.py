from dataclasses import dataclass


@dataclass(frozen=True)
class CommandPolicy:
    command_timeout_sec: float

    def is_stale(self, *, now_sec: float, last_seen_sec: float | None) -> bool:
        if last_seen_sec is None:
            return True
        return now_sec - last_seen_sec > self.command_timeout_sec
