# Deployment

## Environments

Current target:

- local developer machine or dev container
- ROS 2 Humble workspace
- Gazebo Sim runtime
- Go API process
- React UI served by Vite or static hosting

Future deployment can split these into separate services, but the current stack assumes the Go API can run ROS CLI/service calls in a sourced ROS environment.

## Runtime Processes

- ROS/Gazebo stack:
  - `tb3_om_bringup`
  - Gazebo Sim
  - Nav2
  - command mux
  - mission manager
- Backend:
  - `tb3_om_web_api`
- Frontend:
  - `react-map-ui`

## Configuration

- Go API bind address: `TB3_OM_API_ADDR`, default `:8080`.
- React API base URL: `VITE_TB3_OM_API`, default `http://localhost:8080`.
- ROS package config files are defaults/fallbacks; tunable deployment config lives in top-level `robot_config/`.

## CI/CD Overview

Recommended checks:

```bash
colcon build --symlink-install
cd src/tb3_om_web_api && go test ./...
cd react-map-ui && npm ci && npm run build
```

No CI pipeline is defined yet.

## Monitoring Entry Points

- ROS logs: `log/`
- ROS topics/services:
  - `/cmd_vel`
  - `/odom`
  - `/scan`
  - `/mission/status`
  - `/cmd_mux/get_mode`
- Go API logs: process stdout/stderr
- Browser UI: devtools console and network panel

## Deployment Notes

- Source `install/setup.bash` before running ROS-aware processes.
- Start ROS/Gazebo before Go API mission calls.
- Start Go API before React UI mission/mode operations.
