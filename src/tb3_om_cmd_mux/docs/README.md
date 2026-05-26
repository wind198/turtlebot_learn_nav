# tb3_om_cmd_mux

Velocity command arbitration node.

## Responsibilities

- Select the active velocity source.
- Own final `/cmd_vel`.
- Enforce `MANUAL`, `ADAS`, and `E_STOP` modes.

## Non-Responsibilities

- No keyboard handling.
- No path planning.
- No mission lifecycle.

## Related Docs

- [Architecture](architecture.md)
- [Data Flow](data-flow.md)
- [Contracts](contracts.md)
- [Operations](operations.md)
- [Decisions](decisions.md)
