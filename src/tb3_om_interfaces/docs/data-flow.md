# Data Flow

## Mode Control

1. Client requests mode change.
2. Caller uses `SetMode`.
3. Cmd mux validates mode and updates arbitration behavior.
4. Caller may use `GetMode` to read current mode.

## Mission Control

1. Client submits a `PoseStamped` goal through `CreateMission`.
2. Mission manager sends the goal to Nav2.
3. Client uses `MissionStatus` to observe state.
4. Client uses `CancelMission` to stop active navigation.
