#!/usr/bin/env bash
set -e

IMAGE_NAME="xair-temporal-validation-visual-gazebo"

# For WSLg, DISPLAY is usually :0 and /mnt/wslg contains Wayland/X11 sockets.
# This script passes both X11 and WSLg sockets when available.

echo "[XAIR] DISPLAY=${DISPLAY:-not set}"
echo "[XAIR] Starting visual Gazebo for WSL2/WSLg..."

docker run --rm -it \
  --name xair_visual_gazebo \
  --env DISPLAY="${DISPLAY:-:0}" \
  --env WAYLAND_DISPLAY="${WAYLAND_DISPLAY:-wayland-0}" \
  --env XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/mnt/wslg/runtime-dir}" \
  --env PULSE_SERVER="${PULSE_SERVER:-unix:/mnt/wslg/PulseServer}" \
  --env QT_X11_NO_MITSHM=1 \
  --env LIBGL_ALWAYS_SOFTWARE=1 \
  --volume /tmp/.X11-unix:/tmp/.X11-unix:rw \
  --volume /mnt/wslg:/mnt/wslg:rw \
  --volume "$(pwd)/logs:/xair/logs" \
  "${IMAGE_NAME}" ./run.sh gazebo-gui
