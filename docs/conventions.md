# Conventions

## Naming

- ROS packages use prefix `tb3_om_`.
- ROS topics use stable, explicit names:
  - `/teleop/cmd_vel`
  - `/nav2/cmd_vel`
  - `/cmd_vel`
  - `/odom`
  - `/scan`
- Modes are uppercase strings:
  - `MANUAL`
  - `ADAS`
  - `E_STOP`
- React app folder uses kebab case: `react-map-ui`.

## Folder Structure

- `src/`: ROS packages and backend services.
- `react-map-ui/`: frontend application.
- `docs/`: project-level documentation only.
- `robot_config/`: editable starter runtime config outside ROS package source.
- Package-specific docs should live in the package, for example `src/tb3_om_navigation/docs/`.

## Runtime Configuration

- Active runtime config lives outside the install/build tree.
- Default dev root: `/ros2_ws/robot_config`.
- Launch selectors:
  - `config_root`
  - `profile`
  - `mode`
  - `robot`
  - `env`
- Config layer order:
  1. package defaults
  2. `common/<domain>.yaml`
  3. `modes/<mode>/<domain>.yaml`
  4. `robots/<robot>/<domain>.yaml`
  5. `envs/<env>/<domain>.yaml`
  6. `profiles/<profile>.yaml`
  7. explicit launch arguments
- Do not put large nested runtime config directly in environment variables.

## API Conventions

- Browser clients call the Go API, not ROS directly.
- Go API exposes HTTP for commands and WebSocket for streaming state.
- ROS service definitions live in `tb3_om_interfaces`.
- Low-level velocity commands must pass through `tb3_om_cmd_mux`.

## Documentation Rules

- Project docs describe system shape and workflows.
- Module docs describe implementation details.
- Link to module docs instead of duplicating them.
- Keep ADRs short and decision-focused.
- Update `docs/implementation-track.md` for major implementation milestones.

## Engineering Rules

- Prefer existing ROS/Nav2/Gazebo capabilities over custom control logic.
- Keep launch orchestration in bringup packages.
- Keep business/API concerns out of low-level robot control.
- Verify with `colcon build`, `go test`, and frontend build before handoff.
