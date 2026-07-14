# XAIR Visual Gazebo Docker Project

This is the **visual Gazebo** version of the project.

It implements:

```text
AI Simulator
    ↓ /action_intent
Execution Layer
    ↓ /robot_command only if EXECUTE
Gazebo Robot Controller
    ↓ /cmd_vel
TurtleBot3 robot visible in Gazebo
```

The execution layer checks timestamp validity before allowing any robot command.

---

## Build

```bash
docker build -t xair-temporal-validation-visual-gazebo .
```

---

# Run Visual Gazebo on WSL2

Make sure Docker Desktop is running and WSL integration is enabled.

Then run:

```bash
chmod +x run_gazebo_gui_wsl2.sh
./run_gazebo_gui_wsl2.sh
```

If it works, a Gazebo window should open.

---

# Run Visual Gazebo on Linux Desktop

```bash
chmod +x run_gazebo_gui_linux.sh
./run_gazebo_gui_linux.sh
```

---

# Manual Docker command for WSL2

```bash
docker run --rm -it \
  -e DISPLAY=$DISPLAY \
  -e WAYLAND_DISPLAY=$WAYLAND_DISPLAY \
  -e XDG_RUNTIME_DIR=$XDG_RUNTIME_DIR \
  -e PULSE_SERVER=$PULSE_SERVER \
  -e QT_X11_NO_MITSHM=1 \
  -e LIBGL_ALWAYS_SOFTWARE=1 \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  -v /mnt/wslg:/mnt/wslg:rw \
  xair-temporal-validation-visual-gazebo ./run.sh gazebo-gui
```

---

# Test GUI forwarding

```bash
docker run --rm -it \
  -e DISPLAY=$DISPLAY \
  -e QT_X11_NO_MITSHM=1 \
  -e LIBGL_ALWAYS_SOFTWARE=1 \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  -v /mnt/wslg:/mnt/wslg:rw \
  xair-temporal-validation-visual-gazebo ./run.sh test-gui
```

If `xeyes` opens, Docker GUI forwarding works.

---

# Fallback Headless Mode

If Gazebo GUI does not open:

```bash
docker run --rm -it xair-temporal-validation-visual-gazebo ./run.sh gazebo-headless
```

The simulation still works, but without the window.

---

# Expected Logs

You should see:

```text
EXECUTE intent=... action=MOVE_TO
ROBOT EXECUTES MOVE_TO -> /cmd_vel linear.x=0.20
REVOKE intent=... age=750ms > 500ms
```

Meaning the execution layer is correctly blocking stale AI commands.

---

# Important

Visual Gazebo depends on your host GUI setup.

On WSL2, this usually requires:

- Windows 11 with WSLg, or
- an external X server such as VcXsrv

If GUI forwarding is not available, Docker cannot open Gazebo visually even though the ROS/Gazebo simulation itself is working.


---

## Fix included in this version

This version avoids the crashing Gazebo GUI plugin:

```text
libgazebo_ros_eol_gui.so
```

It starts `gzserver` and `gzclient` directly, then spawns TurtleBot3 through ROS.
