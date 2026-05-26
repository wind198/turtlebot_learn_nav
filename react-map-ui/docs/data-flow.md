# Data Flow

## Destination Click

1. User clicks map.
2. UI converts screen position to map coordinates.
3. User sends ADAS goal.
4. UI calls Go API `POST /missions`.

## Mode Buttons

1. User selects `Manual`, `ADAS`, or `Stop`.
2. UI calls Go API `POST /mode`.
3. API updates ROS command mux mode.

## State Stream

1. UI opens WebSocket `/stream`.
2. API sends mode and mission snapshots.
3. UI renders latest state.
