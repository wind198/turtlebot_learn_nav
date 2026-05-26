# Architecture

## Components

- Launch: [`../launch/navigation.launch.py`](../launch/navigation.launch.py)
- Parameters: [`../config/nav2_params.yaml`](../config/nav2_params.yaml)

## Runtime Role

Nav2 receives `NavigateToPose` goals and computes velocity commands.

This package remaps Nav2 command output:

```text
Nav2 /cmd_vel -> /nav2/cmd_vel
```

The command mux decides when `/nav2/cmd_vel` reaches final `/cmd_vel`.

## Boundaries

- Mission lifecycle belongs to `tb3_om_mission_manager`.
- Final command arbitration belongs to `tb3_om_cmd_mux`.
