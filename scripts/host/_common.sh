#!/usr/bin/env bash
set -euo pipefail

if [[ -f /.dockerenv ]]; then
  echo "Error: run this script on the host, not inside the dev container." >&2
  exit 1
fi

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
COMPOSE=(docker compose -f "${ROOT}/infra/docker/docker-compose.yml")
