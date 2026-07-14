#!/usr/bin/env bash
set -e

source /opt/ros/humble/setup.bash
source /xair/ros2_ws/install/setup.bash

MODE="${1:-gazebo-gui}"

if [ "$MODE" = "gazebo-gui" ]; then
  echo "[XAIR] Starting VISUAL Gazebo TurtleBot3 temporal-validation demo"
  echo "[XAIR] DISPLAY=$DISPLAY"
  ros2 launch xair_execution_layer gazebo_temporal_validation.launch.py scenario:=mixed gui:=true

elif [ "$MODE" = "gazebo-headless" ]; then
  echo "[XAIR] Starting headless Gazebo TurtleBot3 temporal-validation demo"
  ros2 launch xair_execution_layer gazebo_temporal_validation.launch.py scenario:=mixed gui:=false

elif [ "$MODE" = "revoke-gui" ]; then
  echo "[XAIR] Starting visual Gazebo REVOKE-heavy scenario"
  ros2 launch xair_execution_layer gazebo_temporal_validation.launch.py scenario:=revoke gui:=true

elif [ "$MODE" = "execute-gui" ]; then
  echo "[XAIR] Starting visual Gazebo EXECUTE-heavy scenario"
  ros2 launch xair_execution_layer gazebo_temporal_validation.launch.py scenario:=execute gui:=true

elif [ "$MODE" = "test-gui" ]; then
  echo "[XAIR] Testing GUI forwarding with xeyes"
  xeyes

elif [ "$MODE" = "no-gazebo" ]; then
  echo "[XAIR] Starting ROS-only temporal-validation demo"
  ros2 launch xair_execution_layer temporal_validation_demo.launch.py scenario:=mixed

elif [ "$MODE" = "bash" ]; then
  exec bash

else
  echo "Unknown mode: $MODE"
  echo "Available: gazebo-gui | gazebo-headless | execute-gui | revoke-gui | test-gui | no-gazebo | bash"
  exit 1
fi
