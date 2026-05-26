# tb3_om_web_api

Go HTTP/WebSocket API for browser and external clients.

## Responsibilities

- Expose mode and mission endpoints.
- Stream basic robot/mode/mission state over WebSocket.
- Keep frontend decoupled from ROS internals.

## Non-Responsibilities

- No low-level velocity control.
- No Nav2 planning.
- No persistent mission storage.

## Related Docs

- [Architecture](architecture.md)
- [Data Flow](data-flow.md)
- [Contracts](contracts.md)
- [Operations](operations.md)
- [Decisions](decisions.md)
