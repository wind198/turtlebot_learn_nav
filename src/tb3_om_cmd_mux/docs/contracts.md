# Contracts

Canonical code and service specs:

- [`../tb3_om_cmd_mux/interface/ros_node.py`](../tb3_om_cmd_mux/interface/ros_node.py)
- [`../tb3_om_cmd_mux/application/cmd_mux_reducer.py`](../tb3_om_cmd_mux/application/cmd_mux_reducer.py)
- [`../../tb3_om_interfaces/srv/SetMode.srv`](../../tb3_om_interfaces/srv/SetMode.srv)
- [`../../tb3_om_interfaces/srv/GetMode.srv`](../../tb3_om_interfaces/srv/GetMode.srv)

## Consumed Topics

- `/teleop/cmd_vel`: `geometry_msgs/Twist`
- `/nav2/cmd_vel`: `geometry_msgs/Twist`

## Produced Topics

- `/cmd_vel`: `geometry_msgs/Twist`

## Services

- `/cmd_mux/set_mode`
- `/cmd_mux/get_mode`

## Parameters

- `default_mode`
- `teleop_topic`
- `nav2_topic`
- `output_topic`
- `estop_publish_period_sec`
- `command_timeout_sec`

## Invariants

- Only this module should publish final `/cmd_vel`.
- Invalid modes are rejected.
