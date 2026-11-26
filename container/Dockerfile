ARG ROS_DISTRO="jazzy"

FROM docker.io/ros:${ROS_DISTRO}

ENV SHELL=/bin/bash

# Install apt dependencies for this project.
RUN --mount=type=cache,target=/var/cache/apt \
  --mount=type=cache,target=/var/lib/apt/lists \
  rm -f /etc/apt/apt.conf.d/docker-clean && \
  # Using ; here to try to install no matter if the update succeeds (this is a dev container)
  DEBIAN_FRONTEND=noninteractive apt-get update; \
  DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    curl \
    build-essential \
    gcc \
    make \
    neovim \
    less \
    htop \
    nano \
    tmux \
    vim \
    wget \
    iputils-ping \
    python3-pip \
    ros-${ROS_DISTRO}-rviz2 \
    ros-${ROS_DISTRO}-xacro \
    ros-${ROS_DISTRO}-ros2-control \
    ros-${ROS_DISTRO}-ros2-controllers \
    python3-pygame \
    libudev-dev \
    libfmt-dev \
    libconsole-bridge-dev \
    libmodbus-dev

# Setup environment
RUN printf "source /root/ws/container/bashrc\n" >> ~/.bashrc

WORKDIR /root/ws

CMD ["/usr/bin/env", "bash"]
