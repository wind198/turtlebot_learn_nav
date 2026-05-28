FROM osrf/ros:humble-desktop

ARG USERNAME=ros
ARG USER_UID=1000
ARG USER_GID=1000
ARG GO_VERSION=1.22.12

RUN apt-get update && apt-get install -y \
    ca-certificates \
    python3-pip \
    python3-rosdep \
    python3-colcon-common-extensions \
    python3-pytest \
    python3-vcstool \
    build-essential \
    git \
    curl \
    wget \
    unzip \
    jq \
    ripgrep \
    fd-find \
    less \
    procps \
    clangd \
    clang-format \
    gdb \
    sudo \
    xauth \
    mesa-utils \
    ros-humble-ros-gz-sim \
    ros-humble-ros-gz-bridge \
    ros-humble-nav2-bringup \
    ros-humble-teleop-twist-keyboard \
    && rm -rf /var/lib/apt/lists/*

RUN set -eux; \
    arch="$(dpkg --print-architecture)"; \
    case "${arch}" in \
      amd64) go_arch=amd64 ;; \
      arm64) go_arch=arm64 ;; \
      *) echo "Unsupported architecture: ${arch}" >&2; exit 1 ;; \
    esac; \
    curl -fsSL "https://go.dev/dl/go${GO_VERSION}.linux-${go_arch}.tar.gz" -o /tmp/go.tgz; \
    tar -C /usr/local -xzf /tmp/go.tgz; \
    rm -f /tmp/go.tgz

ENV PATH="/usr/local/go/bin:${PATH}"

RUN pip3 install --no-cache-dir ruff debugpy

RUN rosdep update

RUN groupadd --gid "${USER_GID}" "${USERNAME}" \
    && useradd --uid "${USER_UID}" --gid "${USER_GID}" -m "${USERNAME}" \
    && echo "${USERNAME} ALL=(root) NOPASSWD:ALL" > "/etc/sudoers.d/${USERNAME}" \
    && chmod 0440 "/etc/sudoers.d/${USERNAME}"

WORKDIR /ros2_ws
RUN chown "${USERNAME}:${USERNAME}" /ros2_ws

USER ${USERNAME}
SHELL ["/bin/bash", "-c"]