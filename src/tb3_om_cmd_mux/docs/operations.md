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
ros2 run tb3_om_cmd_mux cmd_mux
```

## Checks

```bash
ros2 service call /cmd_mux/get_mode tb3_om_interfaces/srv/GetMode "{}"
ros2 topic echo /cmd_vel
```

## Failure Modes

- Robot ignores teleop: mode is not `MANUAL`.
- Robot ignores Nav2: mode is not `ADAS`.
- Robot keeps stopping: mode is `E_STOP`.
