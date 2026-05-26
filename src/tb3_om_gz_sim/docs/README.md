# tb3_om_gz_sim

Gazebo Sim integration for the TurtleBot workspace.

## Responsibilities

- Start Gazebo Sim with the project world.
- Expose robot model assets to Gazebo.
- Bridge core simulation topics into ROS.

## Non-Responsibilities

- No Nav2 configuration.
- No command arbitration.
- No frontend/backend API behavior.

## Related Docs

- [Architecture](architecture.md)
- [Data Flow](data-flow.md)
- [Contracts](contracts.md)
- [Operations](operations.md)
