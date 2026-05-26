# Contracts

Canonical model files:

- [`../models/tb3_om_turtlebot/model.sdf`](../models/tb3_om_turtlebot/model.sdf)
- [`../models/tb3_om_turtlebot/model.config`](../models/tb3_om_turtlebot/model.config)

## Gazebo Topics

The active model expects/produces Gazebo topics that are bridged by `tb3_om_gz_sim`:

- `/cmd_vel`
- `/odom`
- `/scan`

## Compatibility

- Link/frame names should remain stable for Nav2 and TF consumers.
- Topic name changes must be reflected in bridge config and downstream docs.
