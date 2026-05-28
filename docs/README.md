# Robot Arm Workspace Docs

Project-level documentation for the TurtleBot manual + ADAS workspace.

## Summary

This workspace contains a ROS 2 Humble + Gazebo Sim stack for:

- running a simulated TurtleBot-style mobile base
- driving manually with keyboard teleop
- sending ADAS destination goals from a React map UI through a Go API
- routing final velocity commands through a shared command mux

## Quick Start

Build ROS packages:

```bash
colcon build --symlink-install
source install/setup.bash
```

Launch the full robot stack:

```bash
ros2 launch tb3_om_bringup full.launch.py
```

Launch manual mode:

```bash
ros2 launch tb3_om_bringup manual.launch.py
```

Run the Go API:

```bash
cd src/tb3_om_web_api
go run ./cmd/server
```

Run the React UI:

```bash
cd react-map-ui
npm install
npm run dev
```

Initialize editable dev config:

```bash
scripts/host/init-dev-config
```

Launch with explicit runtime selectors:

```bash
ros2 launch tb3_om_bringup full.launch.py \
  profile:=sim_lab_turtlebot_sim \
  mode:=sim \
  robot:=turtlebot_sim \
  env:=lab \
  config_root:=/ros2_ws/robot_config
```

## Docs Map

- [Architecture](architecture.md): system shape and major components
- [Development](development.md): setup, commands, and workflows
- [Deployment](deployment.md): runtime and deployment overview
- [Conventions](conventions.md): project-wide naming and documentation rules
- [ADRs](adr/README.md): architecture decisions
- [Implementation Track](implementation-track.md): current implementation checklist
- [Dev Container Guide](dev-container.getting-started.md): container-based ROS workflow
- [Learning Roadmap](learning-purpose.md): ROS/Nav2/MoveIt learning path

## Important Paths

- `src/`: ROS packages and Go backend
- `react-map-ui/`: React map frontend
- `docs/`: project-level docs
- `robot_config/`: editable starter runtime config outside ROS package source
- `osrf gazebo_models master turtlebot/`: original imported OSRF model source

## Module Docs

- [`src/tb3_om_interfaces/docs/`](../src/tb3_om_interfaces/docs/): shared ROS services
- [`src/tb3_om_description/docs/`](../src/tb3_om_description/docs/): robot model assets
- [`src/tb3_om_gz_sim/docs/`](../src/tb3_om_gz_sim/docs/): Gazebo Sim integration
- [`src/tb3_om_navigation/docs/`](../src/tb3_om_navigation/docs/): Nav2 integration
- [`src/tb3_om_teleop/docs/`](../src/tb3_om_teleop/docs/): keyboard teleop
- [`src/tb3_om_cmd_mux/docs/`](../src/tb3_om_cmd_mux/docs/): command arbitration
- [`src/tb3_om_mission_manager/docs/`](../src/tb3_om_mission_manager/docs/): ADAS mission lifecycle
- [`src/tb3_om_bringup/docs/`](../src/tb3_om_bringup/docs/): launch orchestration
- [`src/tb3_om_web_api/docs/`](../src/tb3_om_web_api/docs/): Go API
- [`react-map-ui/docs/`](../react-map-ui/docs/): React UI
