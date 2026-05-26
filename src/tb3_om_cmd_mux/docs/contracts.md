# Contracts

Canonical code and service specs:

- [`../tb3_om_cmd_mux/cmd_mux.py`](../tb3_om_cmd_mux/cmd_mux.py)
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

## Invariants

- Only this module should publish final `/cmd_vel`.
- Invalid modes are rejected.
