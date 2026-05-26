# Operations

## Run

```bash
source install/setup.bash
cd src/tb3_om_web_api
go run ./cmd/server
```

## Environment

- `TB3_OM_API_ADDR`: bind address, default `:8080`.

## Checks

```bash
curl http://localhost:8080/mode
curl http://localhost:8080/missions/current
```

## Failure Modes

- `502` response: ROS service call failed.
- Empty stream fields: ROS services unavailable or not yet launched.
- CORS is permissive for local development.
