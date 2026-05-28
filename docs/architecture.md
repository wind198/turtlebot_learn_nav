# Architecture

## System Overview

The workspace is organized around a simulated mobile robot with two control modes:

- `MANUAL`: keyboard commands drive the robot.
- `ADAS`: a map destination becomes a Nav2 goal.
- `E_STOP`: command mux publishes zero velocity and blocks motion commands.

High-level flow:

```text
React map UI
  -> Go HTTP/WebSocket API
  -> ROS mission/mode services
  -> Nav2 or teleop
  -> command mux
  -> /cmd_vel
  -> Gazebo Sim TurtleBot
```

## Major Components

- `tb3_om_description`: robot model assets and Gazebo Sim-ready model.
- `tb3_om_gz_sim`: Gazebo Sim world, launch, and ROS-Gazebo bridges.
- `tb3_om_navigation`: Nav2 launch and configuration.
- `tb3_om_teleop`: keyboard teleop launch.
- `tb3_om_cmd_mux`: final velocity command arbitration.
- `tb3_om_mission_manager`: converts destination requests into Nav2 goals.
- `tb3_om_bringup`: top-level launch orchestration.
- `tb3_om_interfaces`: shared ROS service definitions.
- `tb3_om_web_api`: Go API for React and external clients.
- `react-map-ui`: browser UI for mode and mission commands.

## Relationships

- React does not talk directly to ROS.
- Go API calls ROS services using the installed ROS environment.
- Mission manager owns Nav2 goal lifecycle.
- Cmd mux is the only owner of final `/cmd_vel`.
- Gazebo Sim publishes simulated robot state bridged into ROS topics.

## External Services

- Gazebo Sim for simulation.
- Nav2 for autonomous navigation.
- `ros_gz_bridge` for simulator-to-ROS message bridging.
- Browser clients connect to the Go API over HTTP/WebSocket.

## Deployment Shape

Typical local runtime:

- ROS/Gazebo stack in the ROS workspace or dev container.
- Go API in the same ROS-sourced shell.
- React UI served separately by Vite during development.
- Runtime config loaded from top-level `robot_config/`, with dev-container default `config_root=/ros2_ws/robot_config`.

## Runtime Config

Launch files compose external YAML config layers at startup. Package configs are defaults/fallbacks, not the active development source of truth.

Default local selectors:

- `profile=sim_lab_turtlebot_sim`
- `mode=sim`
- `robot=turtlebot_sim`
- `env=lab`
- `config_root=/ros2_ws/robot_config`

Layer order:

1. package defaults
2. `robot_config/common/<domain>.yaml`
3. `robot_config/modes/<mode>/<domain>.yaml`
4. `robot_config/robots/<robot>/<domain>.yaml`
5. `robot_config/envs/<env>/<domain>.yaml`
6. `robot_config/profiles/<profile>.yaml`
7. explicit launch arguments

Module-level details should live beside each package when needed, for example:

- `src/tb3_om_web_api/docs/`
- `react-map-ui/docs/`
- `src/tb3_om_navigation/docs/`
