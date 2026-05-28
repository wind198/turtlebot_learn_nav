# Contracts

Canonical launch files:

- [`../launch/full.launch.py`](../launch/full.launch.py)
- [`../launch/manual.launch.py`](../launch/manual.launch.py)

## Entrypoints

```bash
ros2 launch tb3_om_bringup full.launch.py
ros2 launch tb3_om_bringup manual.launch.py
```

## Compatibility

- Package launch names should remain stable for developer workflows.
- Default mux mode is loaded from runtime config, with node fallback `MANUAL`.
- Launch accepts `config_root`, `profile`, `mode`, `robot`, `env`, and `use_sim_time`.
