# Operations

## Run

```bash
scripts/host/init-dev-config
source install/setup.bash
ros2 launch tb3_om_bringup full.launch.py
```

Manual-only:

```bash
ros2 launch tb3_om_bringup manual.launch.py
```

## Checks

```bash
ros2 node list
ros2 topic list
ros2 service list
```

## Failure Modes

- Missing package: rebuild and source `install/setup.bash`.
- Launch starts but no motion: inspect cmd mux mode and bridge topics.
