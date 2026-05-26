# Data Flow

## Manual Mode

1. `SetMode(MANUAL)` updates mux state.
2. Teleop publishes `/teleop/cmd_vel`.
3. Mux forwards message to `/cmd_vel`.

## ADAS Mode

1. `SetMode(ADAS)` updates mux state.
2. Nav2 publishes `/nav2/cmd_vel`.
3. Mux forwards message to `/cmd_vel`.

## Emergency Stop

1. `SetMode(E_STOP)` updates mux state.
2. Mux publishes zero velocity.
3. Teleop and Nav2 inputs are ignored.
