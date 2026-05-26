# Data Flow

## Full Stack

1. Gazebo Sim starts.
2. Bridge exposes sim topics to ROS.
3. Cmd mux starts in `MANUAL` by default.
4. Mission manager starts.
5. Nav2 starts and publishes ADAS commands to `/nav2/cmd_vel`.

## Manual Stack

1. Gazebo Sim starts.
2. Cmd mux starts in `MANUAL`.
3. Keyboard teleop starts.
4. Manual commands flow through mux to `/cmd_vel`.
