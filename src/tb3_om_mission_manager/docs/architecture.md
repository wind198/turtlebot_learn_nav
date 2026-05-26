# Architecture

## Components

- Node: [`../tb3_om_mission_manager/mission_manager.py`](../tb3_om_mission_manager/mission_manager.py)
- Service specs: [`../../tb3_om_interfaces/srv`](../../tb3_om_interfaces/srv)

## Runtime Role

The mission manager bridges application-level mission requests to Nav2.

It owns:

- current mission state
- active Nav2 goal handle
- cancel/status service behavior

## Boundaries

- Nav2 owns planning and control.
- Go API owns HTTP/WebSocket transport.
- Cmd mux owns final velocity command selection.
