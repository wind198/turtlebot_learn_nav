# tb3_om_teleop

Keyboard teleoperation launch package.

## Responsibilities

- Start `teleop_twist_keyboard`.
- Publish manual velocity commands to `/teleop/cmd_vel`.

## Non-Responsibilities

- No final `/cmd_vel` publishing.
- No mode switching.
- No autonomous navigation.

## Related Docs

- [Contracts](contracts.md)
- [Data Flow](data-flow.md)
