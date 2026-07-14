#!/usr/bin/env bash
set -e

IMAGE_NAME="xair-temporal-validation-visual-gazebo"

echo "[XAIR] Allowing Docker containers to use your X server..."
xhost +local:docker >/dev/null

echo "[XAIR] Starting visual Gazebo..."
docker run --rm -it \
  --name xair_visual_gazebo \
  --env DISPLAY="${DISPLAY}" \
  --env QT_X11_NO_MITSHM=1 \
  --env LIBGL_ALWAYS_SOFTWARE=1 \
  --volume /tmp/.X11-unix:/tmp/.X11-unix:rw \
  --volume "$(pwd)/logs:/xair/logs" \
  "${IMAGE_NAME}" ./run.sh gazebo-gui
