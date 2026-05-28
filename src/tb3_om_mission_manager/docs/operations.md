# Operations

## Run

Usually launched by bringup:

```bash
scripts/host/init-dev-config
source install/setup.bash
ros2 launch tb3_om_bringup full.launch.py
```

Direct:

```bash
ros2 run tb3_om_mission_manager mission_manager
```

## Checks

```bash
ros2 service call /mission/status tb3_om_interfaces/srv/MissionStatus "{}"
ros2 action list | grep navigate_to_pose
```

## Failure Modes

- Create mission rejected: Nav2 action server unavailable.
- Goal accepted but no motion: command mux mode is not `ADAS`.
- Cancel has no effect: no active goal handle.
