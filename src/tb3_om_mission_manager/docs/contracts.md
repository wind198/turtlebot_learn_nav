# Contracts

Canonical code and service specs:

- [`../tb3_om_mission_manager/interface/ros_node.py`](../tb3_om_mission_manager/interface/ros_node.py)
- [`../tb3_om_mission_manager/application/mission_reducer.py`](../tb3_om_mission_manager/application/mission_reducer.py)
- [`../../tb3_om_interfaces/srv/CreateMission.srv`](../../tb3_om_interfaces/srv/CreateMission.srv)
- [`../../tb3_om_interfaces/srv/CancelMission.srv`](../../tb3_om_interfaces/srv/CancelMission.srv)
- [`../../tb3_om_interfaces/srv/MissionStatus.srv`](../../tb3_om_interfaces/srv/MissionStatus.srv)

## Services

- `/mission/create`
- `/mission/cancel`
- `/mission/status`

## External Integration

- Nav2 `NavigateToPose` action server.

## Parameters

- `nav2_action_name`
- `nav2_server_wait_timeout_sec`
- `allow_replace_active`

## Guarantees

- Missing Nav2 action server returns a rejected mission response.
- Mission status is best-effort runtime state, not persistent storage.
