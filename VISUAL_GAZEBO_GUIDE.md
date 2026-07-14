# Visual Gazebo Guide

## Problem

Docker containers do not automatically open graphical windows on the host.  
For Gazebo GUI, the container must be connected to the host display server.

## WSL2 Recommended Setup

1. Use Windows 11 with WSLg.
2. Confirm WSL has display:

```bash
echo $DISPLAY
```

Common value:

```text
:0
```

3. Build image:

```bash
docker build -t xair-temporal-validation-visual-gazebo .
```

4. Run:

```bash
./run_gazebo_gui_wsl2.sh
```

## Test GUI

```bash
docker run --rm -it \
  -e DISPLAY=$DISPLAY \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v /mnt/wslg:/mnt/wslg \
  xair-temporal-validation-visual-gazebo ./run.sh test-gui
```

If xeyes opens, Gazebo should also open.

## If Gazebo still does not open

Use:

```bash
./run_gazebo_gui_wsl2.sh
```

or run headless:

```bash
docker run --rm -it xair-temporal-validation-visual-gazebo ./run.sh gazebo-headless
```

## For VcXsrv

If WSLg is not available:

1. Install VcXsrv on Windows.
2. Launch it with:
   - Multiple windows
   - Disable access control
3. In WSL:

```bash
export DISPLAY=$(grep nameserver /etc/resolv.conf | awk '{print $2}'):0
```

4. Run:

```bash
./run_gazebo_gui_wsl2.sh
```
