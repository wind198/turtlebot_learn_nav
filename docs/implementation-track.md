# Implementation Track

- [x] Workspace/package scaffold
- [x] Description/model adaptation
- [x] Gazebo Sim integration
- [x] ROS-Gazebo bridges
- [x] Teleop manual mode
- [x] Cmd mux/mode service
- [x] Nav2 config
- [x] Mission manager
- [x] Go API
- [x] React map UI
- [x] Full bringup launch
- [ ] Integration tests/manual validation

## Notes

- The original OSRF TurtleBot model is vendored under `tb3_om_description/models/osrf_turtlebot_source`.
- `tb3_om_description/models/tb3_om_turtlebot` is the Gazebo Sim-ready model used by launch files.
- ADAS v1 uses Nav2 `NavigateToPose` through `tb3_om_mission_manager`.
