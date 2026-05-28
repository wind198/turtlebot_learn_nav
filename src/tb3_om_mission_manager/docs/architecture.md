# Architecture

## Components

- ROS adapter: [`../tb3_om_mission_manager/interface/ros_node.py`](../tb3_om_mission_manager/interface/ros_node.py)
- Reducer: [`../tb3_om_mission_manager/application/mission_reducer.py`](../tb3_om_mission_manager/application/mission_reducer.py)
- Domain rules: [`../tb3_om_mission_manager/domain`](../tb3_om_mission_manager/domain)
- Service specs: [`../../tb3_om_interfaces/srv`](../../tb3_om_interfaces/srv)

## Runtime Role

The mission manager bridges application-level mission requests to Nav2.

It owns:

- current mission state
- active Nav2 goal handle
- cancel/status service behavior

Mission state transitions live in the reducer. ROS actions/services are handled by the adapter.

## Boundaries

- Nav2 owns planning and control.
- Go API owns HTTP/WebSocket transport.
- Cmd mux owns final velocity command selection.
