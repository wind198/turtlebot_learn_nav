# Contracts

Canonical code and service specs:

- [`../tb3_om_mission_manager/mission_manager.py`](../tb3_om_mission_manager/mission_manager.py)
- [`../../tb3_om_interfaces/srv/CreateMission.srv`](../../tb3_om_interfaces/srv/CreateMission.srv)
- [`../../tb3_om_interfaces/srv/CancelMission.srv`](../../tb3_om_interfaces/srv/CancelMission.srv)
- [`../../tb3_om_interfaces/srv/MissionStatus.srv`](../../tb3_om_interfaces/srv/MissionStatus.srv)

## Services

- `/mission/create`
- `/mission/cancel`
- `/mission/status`

## External Integration

- Nav2 `NavigateToPose` action server.

## Guarantees

- Missing Nav2 action server returns a rejected mission response.
- Mission status is best-effort runtime state, not persistent storage.
