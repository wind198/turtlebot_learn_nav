# Architecture

## Components

- Server entrypoint: [`../cmd/server/main.go`](../cmd/server/main.go)
- Go module: [`../go.mod`](../go.mod)

## Runtime Role

The API translates HTTP/WebSocket requests into ROS service calls.

It assumes:

- ROS environment is sourced.
- ROS services are available.
- The process can execute `ros2 service call`.

## Boundaries

- ROS service definitions live in `tb3_om_interfaces`.
- Mission execution lives in `tb3_om_mission_manager`.
- Mode arbitration lives in `tb3_om_cmd_mux`.
