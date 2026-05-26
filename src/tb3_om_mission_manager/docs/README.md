# tb3_om_mission_manager

Mission lifecycle node for ADAS destination driving.

## Responsibilities

- Accept destination goals.
- Send goals to Nav2 `NavigateToPose`.
- Expose mission cancel/status services.

## Non-Responsibilities

- No route planning implementation.
- No velocity command publishing.
- No HTTP/WebSocket behavior.

## Related Docs

- [Architecture](architecture.md)
- [Data Flow](data-flow.md)
- [Contracts](contracts.md)
- [Operations](operations.md)
- [Decisions](decisions.md)
