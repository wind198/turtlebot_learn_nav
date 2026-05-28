# Architecture

## Components

- Launch: [`../launch/sim.launch.py`](../launch/sim.launch.py)
- World: [`../worlds/tb3_om_world.sdf`](../worlds/tb3_om_world.sdf)
- Package fallback bridge config: [`../config/bridge.yaml`](../config/bridge.yaml)
- Active sim bridge config: [`../../../robot_config/modes/sim/gz_bridge.yaml`](../../../robot_config/modes/sim/gz_bridge.yaml)

## Runtime Interactions

- Gazebo loads world and robot model.
- `ros_gz_bridge` maps selected Gazebo topics to ROS topics.
- Other ROS packages consume bridged `/odom`, `/scan`, and `/clock`.

## Boundaries

- Robot model definition belongs to `tb3_om_description`.
- Navigation behavior belongs to `tb3_om_navigation`.
