# Data Flow

## Manual Drive

1. Developer starts manual launch.
2. Keyboard input produces `Twist`.
3. Teleop publishes `/teleop/cmd_vel`.
4. Cmd mux forwards to `/cmd_vel` only in `MANUAL` mode.
5. Gazebo bridge forwards command to the robot.
