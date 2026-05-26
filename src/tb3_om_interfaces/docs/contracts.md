# Contracts

Source of truth:

- [`../srv/SetMode.srv`](../srv/SetMode.srv)
- [`../srv/GetMode.srv`](../srv/GetMode.srv)
- [`../srv/CreateMission.srv`](../srv/CreateMission.srv)
- [`../srv/CancelMission.srv`](../srv/CancelMission.srv)
- [`../srv/MissionStatus.srv`](../srv/MissionStatus.srv)

## Semantics

- Modes are strings: `MANUAL`, `ADAS`, `E_STOP`.
- Mission goals use `geometry_msgs/PoseStamped`.
- Service responses include success/accepted state plus human-readable message.

## Compatibility

- Additive service additions are allowed.
- Changing existing field names/types is breaking and requires a new service.
