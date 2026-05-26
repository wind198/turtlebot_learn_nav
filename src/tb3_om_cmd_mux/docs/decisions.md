# Decisions

## Own Final `/cmd_vel`

Context:

- Manual teleop and Nav2 can both produce velocity commands.

Decision:

- Route both through `tb3_om_cmd_mux`.

Tradeoff:

- Adds a small node and mode API.

Consequences:

- Command ownership is explicit.
- Manual/ADAS sources cannot fight over `/cmd_vel`.
