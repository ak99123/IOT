FROM osrf/ros:humble-desktop-full-jammy

ENV DEBIAN_FRONTEND=noninteractive
ENV ROS_DISTRO=humble
ENV PYTHONUNBUFFERED=1
ENV TURTLEBOT3_MODEL=burger
ENV QT_X11_NO_MITSHM=1
ENV LIBGL_ALWAYS_SOFTWARE=1
ENV GAZEBO_MODEL_PATH=/opt/ros/humble/share/turtlebot3_gazebo/models

SHELL ["/bin/bash", "-c"]

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-colcon-common-extensions \
    python3-pip \
    python3-argcomplete \
    ros-humble-turtlebot3 \
    ros-humble-turtlebot3-msgs \
    ros-humble-turtlebot3-gazebo \
    ros-humble-gazebo-ros-pkgs \
    ros-humble-gazebo-ros \
    ros-humble-xacro \
    ros-humble-robot-state-publisher \
    ros-humble-geometry-msgs \
    ros-humble-std-msgs \
    ros-humble-rqt-graph \
    mesa-utils \
    x11-apps \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /xair

COPY ros2_ws /xair/ros2_ws
COPY run.sh /xair/run.sh
COPY README.md /xair/README.md
COPY PROJECT_DOCUMENTATION.md /xair/PROJECT_DOCUMENTATION.md
COPY run_gazebo_gui_linux.sh /xair/run_gazebo_gui_linux.sh
COPY run_gazebo_gui_wsl2.sh /xair/run_gazebo_gui_wsl2.sh
COPY VISUAL_GAZEBO_GUIDE.md /xair/VISUAL_GAZEBO_GUIDE.md

RUN chmod +x /xair/run.sh /xair/run_gazebo_gui_linux.sh /xair/run_gazebo_gui_wsl2.sh

WORKDIR /xair/ros2_ws
RUN source /opt/ros/humble/setup.bash && colcon build --symlink-install

WORKDIR /xair
CMD ["./run.sh", "gazebo-gui"]
