# Contracts

Canonical launch:

- [`../launch/keyboard.launch.py`](../launch/keyboard.launch.py)

## Produced Interfaces

- `/teleop/cmd_vel`: `geometry_msgs/Twist`

## Integration Expectations

- `tb3_om_cmd_mux` consumes `/teleop/cmd_vel`.
- Manual commands reach `/cmd_vel` only when mux mode is `MANUAL`.
