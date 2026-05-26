# Getting started: ROS 2 Humble + Gazebo (Dev Container first)

This guide is for newcomers who want a repeatable workflow: **all development happens inside a Dev Container**, while the host only runs Docker and (optionally) forwards a display for Gazebo. You can copy the layout and commands into any colcon workspace.

---

## 1. Mental model

| Layer | What it is | You run |
|-------|------------|---------|
| **Host** | Your laptop / CI machine with Docker | `make -C make/host …` |
| **Container (`ros_dev`)** | ROS 2 Humble + tools + workspace at `/ros2_ws` | `make -C make/dev-container …` |
| **Workspace** | colcon `src/` packages → `install/` overlay | `colcon build` (often via `make … build`) |

Rules:

1. **Never mix script layers** — `scripts/dev-container/*` only inside the container; `scripts/host/*` only on the host.
2. **Source ROS in every new shell** — use `make` targets or a single `setup_env.sh` (see §3.3).
3. **`build/`, `install/`, `log/` may live in Docker volumes** — not on the host bind mount; reset with `make -C make/dev-container clean`.

```mermaid
flowchart LR
  subgraph host [Host]
    IDE[VS Code / Cursor]
    MakeHost["make -C make/host"]
    Docker[Docker Compose]
  end
  subgraph container [ros_dev container]
    MakeDev["make -C make/dev-container"]
    Colcon[colcon build / test]
    ROS[ros2 launch / run]
    GZ[Gazebo Ignition]
  end
  IDE -->|Reopen in Container| Docker
  MakeHost -->|up / exec / in-container| Docker
  Docker --> container
  MakeDev --> Colcon
  MakeDev --> ROS
  ROS --> GZ
```

---

## 2. Prerequisites (host)

Install on the machine that runs Docker:

- **Docker** and **Docker Compose v2**
- **Dev Containers** extension (VS Code or Cursor)
- For **Gazebo GUI**: display forwarding
  - **Linux desktop:** usually `DISPLAY=:0`
  - **WSL2:** WSLg (built into recent WSL) or an X server (VcXsrv, etc.); set `DISPLAY` in `infra/docker/.env`

You do **not** need ROS 2 installed on the host.

---

## 3. Scaffold a colcon workspace

### 3.1 Directory layout

```text
ros2_ws/
├── src/                         # ROS packages (commit this)
│   ├── my_robot_description/    # models, worlds, Gazebo launch
│   ├── my_robot_bringup/        # top-level ros2 launch
│   └── my_robot_nodes/          # C++ or Python nodes
├── build/                       # colcon (often volume or gitignored)
├── install/                     # overlay — source this after build
├── log/
├── colcon_defaults.yaml         # optional CMAKE defaults
├── .devcontainer/
│   └── devcontainer.json
├── infra/docker/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── .env.example
├── make/
│   ├── dev-container/Makefile   # targets run inside container
│   └── host/Makefile            # targets run on host → forward to container
└── scripts/
    ├── dev-container/           # build, sim, setup_env.sh, …
    └── host/                    # compose-up, in-container, exec, …
```

### 3.2 Create packages

**C++ (ament_cmake):**

```bash
cd /ros2_ws/src
ros2 pkg create --build-type ament_cmake my_cpp_pkg --dependencies rclcpp std_msgs
```

**Python (ament_python):**

```bash
ros2 pkg create --build-type ament_python my_py_pkg --dependencies rclpy std_msgs
```

**Robot description + Gazebo (ament_cmake, install share files):**

Typical layout:

```text
my_robot_description/
├── CMakeLists.txt
├── package.xml
├── models/my_robot/model.sdf
├── worlds/sim_world.sdf
├── launch/sim.launch.py
└── scripts/
    ├── run_ign_gazebo.sh
    └── kill_gz_sim.sh
```

`CMakeLists.txt` installs share content:

```cmake
install(DIRECTORY models worlds launch scripts
  DESTINATION share/${PROJECT_NAME})
```

**Bringup (launch-only, ament_python):**

```xml
<!-- package.xml -->
<exec_depend>my_robot_description</exec_depend>
<exec_depend>ros_gz_sim</exec_depend>
<exec_depend>ros_gz_bridge</exec_depend>
```

### 3.3 Dependencies in `package.xml`

```xml
<depend>rclcpp</depend>              <!-- build + run -->
<depend>ros_gz_sim</depend>
<exec_depend>my_robot_description</exec_depend>  <!-- runtime only -->
<test_depend>ament_cmake_gtest</test_depend>
```

rosdep reads these keys and maps them to `apt` packages on Ubuntu.

### 3.4 Build and overlay

```bash
make -C make/dev-container build
```

Equivalent:

```bash
source /opt/ros/humble/setup.bash
cd /ros2_ws
colcon build
source install/setup.bash
```

Optional `colcon_defaults.yaml` at workspace root:

```yaml
build:
  cmake-args:
    - "-DCMAKE_BUILD_TYPE=RelWithDebInfo"
    - "-DCMAKE_EXPORT_COMPILE_COMMANDS=ON"
```

`RelWithDebInfo` keeps symbols for debugging; `CMAKE_EXPORT_COMPILE_COMMANDS` feeds **clangd**.

**Every new shell** should load the overlay. Use a small helper (e.g. `scripts/dev-container/setup_env.sh`):

```bash
#!/usr/bin/env bash
set +u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
source /opt/ros/humble/setup.bash
[[ -f "${ROOT}/install/setup.bash" ]] && source "${ROOT}/install/setup.bash"
# optional: source "${ROOT}/src/my_robot_bringup/env/defaults.env"
set -u
```

Append to `~/.bashrc` during bootstrap so IDE terminals pick it up automatically.

---

## 4. Managing dependencies

Three channels — use the right one:

| Kind | Declare in | Install via |
|------|------------|-------------|
| ROS / Ubuntu system | `package.xml` | `rosdep install --from-paths src` |
| Heavy / stable base | `infra/docker/Dockerfile` | image rebuild |
| Python (PyPI) | `requirements.txt` per package | `pip3 install -r …` in Dockerfile or container |

### 4.1 rosdep (system / ROS apt packages)

Inside the container, after adding or changing `package.xml`:

```bash
rosdep update
rosdep install --from-paths src --ignore-src -y
```

Wrap that in `scripts/dev-container/install-deps` and call it from `bootstrap` on first container create.

**Dockerfile** — bake common deps so every developer does not reinstall Gazebo stacks daily:

```dockerfile
FROM osrf/ros:humble-desktop

RUN apt-get update && apt-get install -y \
    build-essential git python3-pip \
    ros-humble-ros-gz-sim \
    ros-humble-ros-gz-bridge \
    ros-humble-rosbag2 \
    && rm -rf /var/lib/apt/lists/*

RUN rosdep update
```

Rebuild the Dev Container image after Dockerfile changes: **Dev Containers → Rebuild Container**.

### 4.2 Python (pip)

Per-package `requirements.txt`:

```text
jsonschema==4.23.0
boto3==1.43.13
```

Install at image build:

```dockerfile
COPY src/my_py_pkg/requirements.txt /tmp/requirements.txt
RUN pip3 install --no-cache-dir -r /tmp/requirements.txt
```

After editing `requirements.txt` without rebuilding: `pip3 install -r src/my_py_pkg/requirements.txt` inside the running container.

### 4.3 Runtime environment (`.env`)

```bash
cp infra/docker/.env.example infra/docker/.env
```

Typical variables:

```bash
DISPLAY=:0
ROBOT_NAME=robot-01
# app-specific paths, API keys, sim flags, etc.
```

Compose passes `env_file` and `environment` into `ros_dev`. Restart or recreate the container after editing `.env`.

---

## 5. Dev Container setup

### 5.1 `devcontainer.json` (minimal pattern)

```json
{
  "name": "ros2-humble-dev",
  "dockerComposeFile": ["../infra/docker/docker-compose.yml"],
  "service": "ros_dev",
  "workspaceFolder": "/ros2_ws",
  "remoteUser": "ros",
  "shutdownAction": "stopCompose",
  "postCreateCommand": "make -C make/dev-container bootstrap",
  "postStartCommand": "bash scripts/dev-container/configure_ide.sh"
}
```

- **`postCreateCommand`** — once per image/volume create: rosdep, bashrc, IDE paths.
- **`postStartCommand`** — every container start: refresh clangd / Python paths.

### 5.2 `docker-compose.yml` (minimal pattern)

```yaml
services:
  ros_dev:
    build:
      context: ../..
      dockerfile: infra/docker/Dockerfile
    volumes:
      - ../..:/ros2_ws
      - ros2_ws_build:/ros2_ws/build
      - ros2_ws_install:/ros2_ws/install
      - ros2_ws_log:/ros2_ws/log
    working_dir: /ros2_ws
    network_mode: host          # simplifies localhost services (MinIO, etc.)
    environment:
      - DISPLAY=${DISPLAY:-:0}
    env_file:
      - .env
    command: sleep infinity

volumes:
  ros2_ws_build:
  ros2_ws_install:
  ros2_ws_log:
```

**Why named volumes for `build/` / `install/` / `log/`?**

- Faster I/O on WSL2 and macOS than bind-mounting those trees from the host.
- Source code stays bind-mounted at `/ros2_ws` so git and the IDE see edits immediately.
- **clangd** reads `/ros2_ws/build/compile_commands.json` inside the container after `colcon build`.

**Do not** set a fixed `container_name` on `ros_dev` — the Dev Containers extension expects Compose-managed names.

### 5.3 First open

1. Clone the repository on the host.
2. Open the folder in VS Code / Cursor.
3. Command palette → **Dev Containers: Reopen in Container**.
4. Wait for image build and `postCreateCommand` (`bootstrap`).
5. Build: `make -C make/dev-container build`.

### 5.4 Bootstrap script (inside container only)

`scripts/dev-container/bootstrap` should:

1. Refuse to run if `/.dockerenv` is missing.
2. `source /opt/ros/humble/setup.bash`
3. `rosdep update` and `rosdep install --from-paths src --ignore-src -y`
4. Append `source …/setup_env.sh` to `~/.bashrc` (once)

---

## 6. Host vs container: Make and scripts

### 6.1 `make/dev-container` (inside container)

Each target delegates to `scripts/dev-container/<name>`:

```makefile
.PHONY: build bootstrap sim
build bootstrap sim:
	@bash ../../scripts/dev-container/$@
```

Script guard at top of every dev-container script:

```bash
if [[ ! -f /.dockerenv ]]; then
  echo "Error: run inside the dev container" >&2
  exit 1
fi
source "$(dirname "$0")/_common.sh"   # sources setup_env.sh, cd /ros2_ws
```

**Common targets:**

| Target | Typical action |
|--------|----------------|
| `bootstrap` | rosdep + bashrc |
| `build` | `colcon build` + refresh IDE metadata |
| `clean` | remove build/install/log volumes or dirs |
| `test` | `colcon test` / `pytest` |
| `sim` | `ros2 launch …` (Gazebo only) |
| `launch-*` | full application stacks |

Example `scripts/dev-container/build`:

```bash
source _common.sh
colcon build
```

Example `scripts/dev-container/sim`:

```bash
source _common.sh
ros2 launch my_robot_bringup sim.launch.py
```

### 6.2 `make/host` (on host)

Host-only lifecycle:

```makefile
up:
	@bash ../../scripts/host/compose-up

down:
	@bash ../../scripts/host/compose-down

exec:
	@bash ../../scripts/host/exec $(filter-out $@,$(MAKECMDGOALS))
```

Forward dev-container targets through the running container:

```makefile
DEV_TARGETS := build test sim bootstrap
$(DEV_TARGETS):
	@bash ../../scripts/host/in-container $@
```

`scripts/host/in-container`:

```bash
docker compose -f infra/docker/docker-compose.yml up -d ros_dev
exec docker compose exec ros_dev bash -lc \
  "cd /ros2_ws && make -C make/dev-container $*"
```

`scripts/host/_common.sh` guard:

```bash
if [[ -f /.dockerenv ]]; then
  echo "Error: run on the host, not inside the container" >&2
  exit 1
fi
```

### 6.3 Quick reference

| Goal | Dev Container terminal | Host (no IDE terminal) |
|------|------------------------|-------------------------|
| Build | `make -C make/dev-container build` | `make -C make/host build` |
| Tests | `make -C make/dev-container test` | `make -C make/host test` |
| Gazebo sim | `make -C make/dev-container sim` | `make -C make/host sim` |
| Shell in container | (already inside) | `make -C make/host exec` |
| Start container | — | `make -C make/host up` |
| CI build+test | — | `make -C make/host ci-build` |

`ci-build` usually runs a separate `docker-compose.ci.yml` that executes `bootstrap`, `build`, and `test` non-interactively.

---

## 7. Integrating Gazebo (Gazebo Sim 6 / Ignition Fortress)

ROS 2 Humble pairs with **Gazebo Sim 6** (`ign gazebo`) through:

- **`ros_gz_sim`** — run simulation
- **`ros_gz_bridge`** — bridge Ignition topics ↔ ROS 2 topics

### 7.1 Recommended package split

| Package | Responsibility |
|---------|----------------|
| `my_robot_description` | SDF models, worlds, `run_ign_gazebo.sh`, low-level `sim.launch.py` |
| `my_robot_bringup` | Application launch: Gazebo + bridge + your nodes |
| Your node packages | Subscribe/publish on bridged ROS topics |

### 7.2 Starting Gazebo from a shell script

`scripts/run_ign_gazebo.sh` (installed into share):

```bash
#!/usr/bin/env bash
set -euo pipefail
WORLD="${1:?world SDF path required}"
shift || true

cleanup() {
  pkill -TERM -f "ign gazebo" 2>/dev/null || true
  pkill -TERM -f "ign-gui" 2>/dev/null || true
}
trap cleanup INT TERM EXIT

if [[ "${GZ_SIM_HEADLESS:-}" == "1" ]]; then
  ign gazebo -s "${WORLD}" --force-version 6 "$@" &
else
  ign gazebo "${WORLD}" --force-version 6 "$@" &
fi
GAZEBO_PID=$!
wait "${GAZEBO_PID}" 2>/dev/null || true
```

- **`-s`** — server-only (no GUI); use for CI, headless servers, or when display forwarding fails.
- **`--force-version 6`** — matches ROS Humble Fortress stack.

Launch it from `sim.launch.py` with `ExecuteProcess` and `on_exit=Shutdown()` so the whole launch stops if Gazebo dies.

### 7.3 Display / GUI checklist

1. Copy `infra/docker/.env.example` → `infra/docker/.env`.
2. Set `DISPLAY=:0` (Linux) or the value your X server / WSLg expects.
3. Recreate the container; verify: `echo $DISPLAY` (must not be empty or `0` alone — use `:0`).
4. `make -C make/dev-container build` then `make -C make/dev-container sim`.
5. In the Gazebo window:
   - Open the **plugin** menu → add **Key Publisher** (required for keyboard driving in many worlds).
   - Click inside the **3D view** (not side panels).
   - Press **Play** if the world is paused.

**Drive with arrow keys (typical diff-drive world):**

| Key | Action |
|-----|--------|
| ↑ | Forward |
| ↓ | Backward |
| ← | Turn left |
| → | Turn right |

**Debug keyboard in a second terminal:**

```bash
# while sim runs — prints integers when keys are pressed in the 3D view
ros2 topic echo /keyboard/keypress
```

(or a `make monitor-keyboard` wrapper script).

### 7.4 ROS ↔ Gazebo bridge

In bringup launch, start **`ros_gz_bridge`** with a parameter file mapping Ignition ↔ ROS names, for example:

- `/clock` ↔ `clock`
- camera image / camera_info
- `/keyboard/keypress` for teleop debugging
- model pose / odometry as needed

Pattern:

```bash
ros2 run ros_gz_bridge parameter_bridge \
  /model/my_robot/odometry@nav_msgs/msg/Odometry[ignition.msgs.Odometry \
  ...
```

Add sensors in three steps:

1. **SDF / Gazebo plugin** publishes an Ignition topic.
2. **Bridge** exposes it on ROS 2.
3. **Your node** subscribes on the ROS side (or record in rosbag2).

### 7.5 Full sim stack vs sim-only

| Mode | What runs |
|------|-----------|
| **Sim only** | Gazebo + robot world |
| **Full sim stack** | Gazebo + bridge + application nodes (logging, teleop, upload, …) |

Wire with separate make targets or launch files, e.g. `sim.launch.py` vs `app_sim.launch.py`.

Set sim-specific env before launch when nodes behave differently in simulation:

```bash
export DATA_RECORDER_IS_SIM=true
export GZ_SIM_HEADLESS=0   # or 1 for headless
```

### 7.6 Headless / CI

```bash
export GZ_SIM_HEADLESS=1
export QT_QPA_PLATFORM=offscreen
make -C make/dev-container sim
```

Use this on machines without GPU display or in automated tests.

### 7.7 Cleanup

- Stop: **Ctrl+C** in the launch terminal.
- Orphaned GUI/processes: keep a `kill_gz_sim.sh` that `pkill`s `ign gazebo`, `ign-gui`, etc., and register it on launch `OnShutdown`.

---

## 8. Suggested first-day workflow

1. **Host:** install Docker + Dev Containers; clone repo.
2. **IDE:** Reopen in Container → wait for bootstrap.
3. **Container:** `make -C make/dev-container build`.
4. **Container:** `make -C make/dev-container sim` — confirm Gazebo window and robot model.
5. **Second terminal:** monitor keyboard or odometry while driving.
6. **Container:** launch full stack (bringup + bridge + nodes).
7. **Container:** `make -C make/dev-container test`.

---

## 9. Troubleshooting

| Symptom | Fix |
|---------|-----|
| **Reopen in Container fails** | `make -C make/host down`; remove stale containers (`docker ps -a`); **Rebuild Container** (not only Reopen). |
| **`ros2: command not found`** | `source /opt/ros/humble/setup.bash` and `source install/setup.bash`, or use `make` targets that source `setup_env.sh`. |
| **Gazebo: could not connect to display** | Set `DISPLAY` in `infra/docker/.env`; on WSL2 enable WSLg or an X server; avoid bare `DISPLAY=0` — use `:0`. |
| **Gazebo OGRE / GLX / segfault** | Try `GZ_SIM_HEADLESS=1`; update GPU drivers on host; use server-only `-s` mode. |
| **Package not found after build** | Re-source `install/setup.bash`; rebuild the package: `colcon build --packages-select my_pkg`. |
| **rosdep: unable to locate package** | Add missing keys to `package.xml`; run `rosdep install` again; for obscure deps, add explicit `apt` line in Dockerfile. |
| **clangd / IntelliSense stale** | Run `colcon build` (exports `compile_commands.json`); point clangd at `/ros2_ws/build`; reload IDE window. |
| **Pylance cannot import install-space modules** | Regenerate `.python-path.env` or equivalent in post-build hook; reload window. |
| **Slow colcon on bind mount** | Move `build/`, `install/`, `log/` to Docker named volumes (see §5.2). |
| **Host `make build` does nothing** | Run `make -C make/host up` first; ensure `in-container` targets the `ros_dev` service. |

---

## 10. Copying this layout to a new project

Checklist:

1. Create `src/`, `.devcontainer/`, `infra/docker/` (Dockerfile + compose + `.env.example`).
2. Add `scripts/dev-container/setup_env.sh`, `bootstrap`, `build`, and guards on `/.dockerenv`.
3. Add `scripts/host/compose-up`, `in-container`, `exec`, and host guard (reject `/.dockerenv`).
4. Add `make/dev-container/Makefile` and `make/host/Makefile` with forwarded targets.
5. Declare ROS deps in each `package.xml`; run `rosdep install` in bootstrap.
6. Put Gazebo assets in a `*_description` package; bringup in `*_bringup`.
7. Set `DISPLAY` for GUI sim; use `GZ_SIM_HEADLESS=1` for CI.

After that, day-to-day work is always: **Reopen in Container → `make -C make/dev-container build` → launch or test.**
