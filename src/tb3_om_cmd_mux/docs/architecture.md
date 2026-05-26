# Architecture

## Components

- Node: [`../tb3_om_cmd_mux/cmd_mux.py`](../tb3_om_cmd_mux/cmd_mux.py)
- Interfaces: [`../../tb3_om_interfaces/srv`](../../tb3_om_interfaces/srv)

## Runtime Role

The mux subscribes to:

- `/teleop/cmd_vel`
- `/nav2/cmd_vel`

It publishes:

- `/cmd_vel`

## Mode Behavior

- `MANUAL`: forward teleop commands.
- `ADAS`: forward Nav2 commands.
- `E_STOP`: publish zero velocity.
