# Development

## Local Setup

Preferred environment:

- ROS 2 Humble
- Gazebo Sim packages for Humble
- Go
- Node.js + npm

The host/container workflow is described in [Dev Container Guide](dev-container.getting-started.md).

## Build Commands

ROS workspace:

```bash
colcon build --symlink-install
source install/setup.bash
```

Initialize editable dev runtime config:

```bash
scripts/host/init-dev-config
```

Runtime config edits under `robot_config/` only require launch/node restart, not rebuild.

Default launch selectors:

```bash
profile=sim_lab_turtlebot_sim
mode=sim
robot=turtlebot_sim
env=lab
config_root=/ros2_ws/robot_config
```

Go API:

```bash
cd src/tb3_om_web_api
go test ./...
go run ./cmd/server
```

React UI:

```bash
cd react-map-ui
npm install
npm run dev
npm run build
```

## Launch Commands

Full stack:

```bash
source install/setup.bash
ros2 launch tb3_om_bringup full.launch.py
```

Manual mode:

```bash
source install/setup.bash
ros2 launch tb3_om_bringup manual.launch.py
```

Gazebo only:

```bash
source install/setup.bash
ros2 launch tb3_om_gz_sim sim.launch.py
```

## Testing

Baseline checks:

```bash
colcon build --symlink-install
cd src/tb3_om_web_api && go test ./...
cd react-map-ui && npm run build
```

Runtime checks:

```bash
ros2 topic list
ros2 topic echo /cmd_vel
ros2 topic echo /odom
ros2 topic echo /scan
ros2 service list
```

## Debugging Entry Points

- Motion arbitration: `tb3_om_cmd_mux`
- ADAS goal flow: `tb3_om_mission_manager`
- Sim topics: `robot_config/modes/sim/gz_bridge.yaml`
- Nav2 behavior: `robot_config/common/navigation.yaml`
- API requests: `src/tb3_om_web_api/cmd/server`
- UI behavior: `react-map-ui/src`

## Workflow

- Keep project-level docs in `docs/`.
- Keep package-specific details in that package folder.
- Keep active runtime config outside `build/`, `install/`, and ROS package source; use top-level `robot_config/`.
- Treat package `config/` files as defaults/fallbacks; tune deployment config in `robot_config/`.
- Update [Implementation Track](implementation-track.md) when completing major work.
- Run build checks before handing off changes.
