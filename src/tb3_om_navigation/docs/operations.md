# Operations

## Run

Usually launched by bringup:

```bash
scripts/host/init-dev-config
source install/setup.bash
ros2 launch tb3_om_bringup full.launch.py
```

Direct launch:

```bash
ros2 launch tb3_om_navigation navigation.launch.py
```

## Checks

```bash
ros2 action list | grep navigate_to_pose
ros2 topic echo /nav2/cmd_vel
ros2 topic echo /scan
ros2 topic echo /odom
```

## Common Issues

- No action server: Nav2 lifecycle/startup issue.
- No movement: mode is not `ADAS` or cmd mux is blocking Nav2 output.
- Poor navigation: tune `robot_config/common/navigation.yaml` or higher-precedence override files.
