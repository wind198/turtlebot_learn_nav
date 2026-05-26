# 001: Use Go API and Nav2 for ADAS Destination Driving

## Context

The project needs manual keyboard control and autonomous destination driving from a React map UI.

The frontend should not own robot control logic or publish low-level velocity commands directly.

## Decision

Use:

- React for operator UI.
- Go HTTP/WebSocket API for external app integration.
- ROS mission manager for Nav2 goal lifecycle.
- Nav2 `NavigateToPose` for ADAS destination driving.
- Command mux for final `/cmd_vel` arbitration.

## Alternatives

- React directly talks to ROS through `rosbridge_suite`.
- Go API implements route planning and velocity control.
- Separate manual and ADAS command paths both publish `/cmd_vel`.

## Consequences

- Frontend remains decoupled from ROS internals.
- Nav2 owns route planning, local control, obstacle avoidance, and recovery.
- Command ownership is explicit and safer.
- Go API must run where ROS service calls are available.
