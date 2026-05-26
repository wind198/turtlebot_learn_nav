# Architecture

## Components

- App entrypoint: [`../src/App.jsx`](../src/App.jsx)
- Styles: [`../src/styles.css`](../src/styles.css)
- Package config: [`../package.json`](../package.json)

## Runtime Role

The UI is an operator-facing client for the Go API.

It handles:

- mode button actions
- destination selection
- mission create/cancel actions
- WebSocket state display

## Boundaries

- Go API owns backend transport.
- ROS owns mission/mode behavior.
- UI should not depend on ROS topic/service details.
