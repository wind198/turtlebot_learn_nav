# Data Flow

## Simulation Startup

1. Launch appends model path to `GZ_SIM_RESOURCE_PATH`.
2. Gazebo Sim starts with `tb3_om_world.sdf`.
3. World includes `tb3_om_turtlebot`.
4. Bridge starts from the highest-precedence `gz_bridge.yaml`, falling back to the package bridge config.

## Command and State Flow

1. ROS publishes `/cmd_vel`.
2. Bridge forwards command to Gazebo.
3. Gazebo diff-drive updates robot motion.
4. Gazebo publishes `/odom` and `/scan`.
5. Bridge forwards state/sensor topics to ROS.
