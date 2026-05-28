# Architecture

## Components

- Server entrypoint: [`../cmd/server/main.go`](../cmd/server/main.go)
- API layer: [`../internal/api`](../internal/api)
- ROS adapter: [`../internal/ros`](../internal/ros)
- Config: [`../internal/config`](../internal/config)
- Go module: [`../go.mod`](../go.mod)

## Runtime Role

The API translates HTTP/WebSocket requests into ROS service calls through an adapter interface.

It assumes:

- ROS environment is sourced.
- ROS services are available.
- The current adapter can execute `ros2 service call`.

## Boundaries

- ROS service definitions live in `tb3_om_interfaces`.
- Mission execution lives in `tb3_om_mission_manager`.
- Mode arbitration lives in `tb3_om_cmd_mux`.
