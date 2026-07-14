# Fix Notes

The previous version tried to launch:

```text
/opt/ros/humble/share/turtlebot3_gazebo/launch/turtlebot3_empty_world.launch.py
```

Some ROS 2 Humble TurtleBot3 installations do not include that launch file.

This fixed version starts Gazebo using:

```text
gazebo_ros/launch/gazebo.launch.py
```

Then it spawns the TurtleBot3 Burger model using:

```text
gazebo_ros spawn_entity.py
```

This is more reliable inside Docker.
