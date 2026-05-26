# Architecture

## Structure

- `models/tb3_om_turtlebot`: active Gazebo Sim model.
- `models/osrf_turtlebot_source`: original imported OSRF model source.

## Runtime Role

Gazebo Sim loads `tb3_om_turtlebot` through `GZ_SIM_RESOURCE_PATH`.

The model owns:

- base link and wheel links
- differential drive plugin
- lidar sensor
- odometry and command topic names

## Boundaries

- Sensor/control topic bridges belong to `tb3_om_gz_sim`.
- Nav2 behavior belongs to `tb3_om_navigation`.
