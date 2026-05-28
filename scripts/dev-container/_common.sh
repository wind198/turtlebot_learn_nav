#!/usr/bin/env bash
set -euo pipefail

if [[ ! -f /.dockerenv ]]; then
  echo "Error: run this script inside the dev container." >&2
  exit 1
fi

ROOT="/ros2_ws"
cd "${ROOT}"

# shellcheck source=/dev/null
source /opt/ros/humble/setup.bash
if [[ -f "${ROOT}/install/setup.bash" ]]; then
  # shellcheck source=/dev/null
  source "${ROOT}/install/setup.bash"
fi

export GAZEBO_MODEL_PATH="${ROOT}/src/tb3_om_description/models:${GAZEBO_MODEL_PATH:-}"
export GZ_SIM_RESOURCE_PATH="${ROOT}/src/tb3_om_description/models:${ROOT}/src/tb3_om_gz_sim/worlds:${GZ_SIM_RESOURCE_PATH:-}"
