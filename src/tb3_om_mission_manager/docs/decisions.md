# Decisions

## Use Nav2 for Goal Execution

Context:

- ADAS v1 needs single destination driving.

Decision:

- Mission manager sends Nav2 `NavigateToPose` goals instead of implementing route planning.

Tradeoff:

- Requires Nav2 runtime configuration.

Consequences:

- Planning, local control, obstacle handling, and recovery remain in Nav2.
