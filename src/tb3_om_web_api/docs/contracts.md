# Contracts

Canonical implementation:

- [`../cmd/server/main.go`](../cmd/server/main.go)

## HTTP Endpoints

- `GET /mode`
- `POST /mode`
- `POST /missions`
- `GET /missions/current`
- `DELETE /missions/current`
- `GET /stream` as WebSocket upgrade

## ROS Services Used

- `/cmd_mux/set_mode`
- `/cmd_mux/get_mode`
- `/mission/create`
- `/mission/cancel`
- `/mission/status`

Source of truth:

- [`../../tb3_om_interfaces/srv`](../../tb3_om_interfaces/srv)

## Compatibility

- HTTP response shape is currently minimal and should be treated as unstable.
- ROS service contracts are the canonical internal API.
