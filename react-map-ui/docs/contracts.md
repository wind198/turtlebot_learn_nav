# Contracts

Canonical implementation:

- [`../src/App.jsx`](../src/App.jsx)
- [`../src/apiClient.js`](../src/apiClient.js)
- [`../src/coordinates.js`](../src/coordinates.js)

## API Dependency

The UI calls `tb3_om_web_api`.

Expected endpoints:

- `POST /mode`
- `POST /missions`
- `DELETE /missions/current`
- `WS /stream`

## Configuration

- `VITE_TB3_OM_API`: API base URL.
- Default: `http://localhost:8080`.

## Compatibility

- UI should treat API text payloads as display-only unless formalized later.
- Exact ROS contracts belong to `tb3_om_interfaces`.
