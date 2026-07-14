# Project Documentation

## Title

Execution Layer for Robotic Arm: Temporal Validation of Action Intents

## Implementation Used

This Docker project uses ROS 2 Humble and Gazebo with TurtleBot3. TurtleBot3 is used as the simulated actuator because it is lightweight, easy to run in Docker, and controllable through the standard `/cmd_vel` topic.

The assignment allows a simulated robotic arm or TurtleBot3 in Gazebo, so this implementation uses TurtleBot3 as the Gazebo robot.

## Problem

AI systems can make robot decisions based on sensor data, but the decisions may arrive late. If the robot executes an old command, the real situation may already have changed.

## Solution

An execution layer is placed between the AI simulator and the robot.

It checks each incoming action intent using timestamp and validity window.

## Architecture

```text
AI Simulator
    |
    | /action_intent
    v
Execution Layer
    |
    | /robot_command only when EXECUTE
    v
Gazebo Robot Controller
    |
    | /cmd_vel
    v
TurtleBot3 in Gazebo
```

## Validation Logic

```text
intent_age_ms = current_time - intent_creation_time
```

If:

```text
intent_age_ms <= validity_window_ms
```

the decision is:

```text
EXECUTE
```

Otherwise:

```text
REVOKE
```

## Demo Scenarios

### EXECUTE

The AI simulator creates an intent and publishes it quickly.

Example:

```text
validity_window_ms = 500
delay = 150 ms
```

Result:

```text
EXECUTE
```

### REVOKE

The AI simulator creates an intent but delays publishing.

Example:

```text
validity_window_ms = 500
delay = 800 ms
```

Result:

```text
REVOKE
```

## Robot Behavior

When a `MOVE_TO` intent is executed, the controller publishes a forward velocity to `/cmd_vel`.

When a `STOP` intent is executed, it publishes zero velocity.

When a `RESUME` intent is executed, it publishes a small forward velocity.

Revoked intents never reach `/cmd_vel`.
