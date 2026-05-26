# Contracts

Canonical config:

- [`../config/nav2_params.yaml`](../config/nav2_params.yaml)
- [`../launch/navigation.launch.py`](../launch/navigation.launch.py)

## Consumed Interfaces

- Nav2 `NavigateToPose` action.
- `/odom`
- `/scan`
- TF frames.

## Produced Interfaces

- `/nav2/cmd_vel`

## Compatibility

- Keep `/nav2/cmd_vel` stable for command mux integration.
- Frame names must match the robot model and localization stack.
