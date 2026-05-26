# Operations

## Runtime Requirements

- Installed by `colcon build`.
- Model path must be visible to Gazebo Sim.
- `tb3_om_gz_sim` launch sets `GZ_SIM_RESOURCE_PATH`.

## Failure Modes

- Robot does not spawn: model path or SDF issue.
- No movement: diff-drive plugin topic mismatch.
- No scan: lidar sensor or bridge topic mismatch.

## Debugging

Check installed model files:

```bash
ros2 pkg prefix tb3_om_description
```
