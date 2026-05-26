# tb3_om_navigation

Nav2 configuration for ADAS destination driving.

## Responsibilities

- Launch Nav2 navigation stack.
- Provide project Nav2 parameters.
- Remap Nav2 velocity output to `/nav2/cmd_vel`.

## Non-Responsibilities

- No mission API ownership.
- No final `/cmd_vel` ownership.
- No frontend/backend behavior.

## Related Docs

- [Architecture](architecture.md)
- [Data Flow](data-flow.md)
- [Contracts](contracts.md)
- [Operations](operations.md)
