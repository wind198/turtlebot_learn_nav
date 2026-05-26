# Data Flow

## ADAS Goal

1. Mission manager sends `NavigateToPose`.
2. Nav2 plans and follows a path.
3. Nav2 publishes velocity commands to `/nav2/cmd_vel`.
4. Cmd mux forwards commands only in `ADAS` mode.
5. Gazebo receives final `/cmd_vel` through bridge.

## Sensor Inputs

Nav2 consumes:

- `/odom`
- `/scan`
- TF frames
- map/localization inputs when configured
