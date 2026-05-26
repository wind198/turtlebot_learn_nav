# Decisions

## Use Go as API Boundary

Context:

- Browser clients need a stable app-facing API.
- ROS internals should not be exposed directly to React.

Decision:

- Use a Go HTTP/WebSocket service between React and ROS.

Tradeoff:

- Requires ROS environment access from the API process.

Consequences:

- Frontend stays simple.
- Auth/session/API concerns can be added without changing ROS nodes.
