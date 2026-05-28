#!/usr/bin/env bash

ROOT="/ros2_ws"

# shellcheck source=/dev/null
source /opt/ros/humble/setup.bash

if [[ -f "${ROOT}/install/setup.bash" ]]; then
  # shellcheck source=/dev/null
  source "${ROOT}/install/setup.bash"
fi

export PATH="/usr/local/go/bin:${PATH}"
export GAZEBO_MODEL_PATH="${ROOT}/src/tb3_om_description/models:${GAZEBO_MODEL_PATH:-}"
export GZ_SIM_RESOURCE_PATH="${ROOT}/src/tb3_om_description/models:${ROOT}/src/tb3_om_gz_sim/worlds:${GZ_SIM_RESOURCE_PATH:-}"
