# Gazebo GUI Plugin Crash Fix

The previous visual version used the ROS Gazebo launch file:

```text
gazebo_ros/launch/gazebo.launch.py
```

That launch file may start Gazebo GUI with:

```text
--gui-client-plugin=libgazebo_ros_eol_gui.so
```

On Docker + WSL2 this can crash with:

```text
[gzclient]: process has died, exit code -6
```

This fixed version avoids that plugin.

It starts:

```text
gzserver empty.world -s libgazebo_ros_init.so -s libgazebo_ros_factory.so
gzclient --verbose
```

Then it spawns TurtleBot3 using:

```text
gazebo_ros spawn_entity.py
```

This keeps ROS/Gazebo integration but removes the crashing GUI plugin.
