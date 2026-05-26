# Data Flow

## Mode Change

1. Client sends `POST /mode`.
2. API calls `/cmd_mux/set_mode`.
3. Cmd mux updates arbitration mode.

## Mission Create

1. Client sends `POST /missions`.
2. API converts request into mission service payload.
3. API calls `/mission/create`.
4. Mission manager sends Nav2 goal.

## Stream

1. Client connects to `WS /stream`.
2. API polls mode and mission status.
3. API sends state snapshots to the browser.
