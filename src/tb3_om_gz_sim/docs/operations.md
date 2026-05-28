# Operations

## Run

```bash
scripts/host/init-dev-config
source install/setup.bash
ros2 launch tb3_om_gz_sim sim.launch.py
```

## Checks

```bash
ros2 topic list
ros2 topic echo /odom
ros2 topic echo /scan
```

## Common Issues

- Missing model: check package install and `GZ_SIM_RESOURCE_PATH`.
- Empty topics: check bridge config and Gazebo topic names.
- No motion: verify `/cmd_vel` reaches Gazebo.
