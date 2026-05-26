# Data Flow

## Create Mission

1. Client calls `/mission/create` with a `PoseStamped`.
2. Mission manager waits for Nav2 action server.
3. Mission manager sends `NavigateToPose`.
4. Mission state becomes active after Nav2 accepts the goal.

## Cancel Mission

1. Client calls `/mission/cancel`.
2. Mission manager cancels active Nav2 goal if present.
3. Mission state reports cancel progress.

## Status

1. Client calls `/mission/status`.
2. Mission manager returns current state and message.
