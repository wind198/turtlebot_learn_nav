# Architecture

## Components

- ROS adapter: [`../tb3_om_cmd_mux/interface/ros_node.py`](../tb3_om_cmd_mux/interface/ros_node.py)
- Reducer: [`../tb3_om_cmd_mux/application/cmd_mux_reducer.py`](../tb3_om_cmd_mux/application/cmd_mux_reducer.py)
- Domain rules: [`../tb3_om_cmd_mux/domain`](../tb3_om_cmd_mux/domain)
- Interfaces: [`../../tb3_om_interfaces/srv`](../../tb3_om_interfaces/srv)

## Runtime Role

The mux subscribes to:

- `/teleop/cmd_vel`
- `/nav2/cmd_vel`

It publishes:

- `/cmd_vel`

The ROS adapter owns ROS handles only. Arbitration decisions live in the reducer.

## Mode Behavior

- `MANUAL`: forward teleop commands.
- `ADAS`: forward Nav2 commands.
- `E_STOP`: publish zero velocity.
- stale active source: publish zero once and clear active source.
