# Contracts

Canonical specs:

- [`../config/bridge.yaml`](../config/bridge.yaml)
- [`../worlds/tb3_om_world.sdf`](../worlds/tb3_om_world.sdf)

## ROS Topics

Exposed by this module:

- `/cmd_vel`
- `/odom`
- `/scan`
- `/clock`

## Compatibility

- Bridge topic names must match the active SDF model.
- Message type changes require updates to bridge config and dependent packages.
