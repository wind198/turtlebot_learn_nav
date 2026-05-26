# Architecture

## Launch Entrypoints

- [`../launch/full.launch.py`](../launch/full.launch.py): simulation + mux + mission manager + Nav2.
- [`../launch/manual.launch.py`](../launch/manual.launch.py): simulation + mux + keyboard teleop.

## Runtime Role

Bringup coordinates package startup order through ROS launch composition.

It depends on:

- `tb3_om_gz_sim`
- `tb3_om_cmd_mux`
- `tb3_om_mission_manager`
- `tb3_om_navigation`
- `tb3_om_teleop`
