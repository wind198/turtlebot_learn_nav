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
- Sim topics: `tb3_om_gz_sim/config/bridge.yaml`
- Nav2 behavior: `tb3_om_navigation/config/nav2_params.yaml`
- API requests: `src/tb3_om_web_api/cmd/server`
- UI behavior: `react-map-ui/src`

## Workflow

- Keep project-level docs in `docs/`.
- Keep package-specific details in that package folder.
- Update [Implementation Track](implementation-track.md) when completing major work.
- Run build checks before handing off changes.
