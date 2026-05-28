# Contracts

Canonical example specs:

- [`../config/bridge.yaml`](../config/bridge.yaml)
- [`../worlds/tb3_om_world.sdf`](../worlds/tb3_om_world.sdf)

Active dev bridge config lives in top-level `robot_config`, normally `modes/sim/gz_bridge.yaml`.

## ROS Topics

Exposed by this module:

- `/cmd_vel`
- `/odom`
- `/scan`
- `/clock`

## Compatibility

- Bridge topic names must match the active SDF model.
- Message type changes require updates to bridge config and dependent packages.
