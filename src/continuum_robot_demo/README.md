# Softrobot Demo

This package contains multiple demos to run continuum robots in ROS2.

All of them are written in python.

## `cos_joint_broadcaster`

A demo that publishes on `/soft_joint_states` in order to move a softrobot urdf.

## `forward_controller_demo`

Sends a similar motion like the [`cos_joint_broadcaster`](#cosjointbroadcaster) through a feed_forward_controller to a softrobot.


## `softjtc_controller`

Sends a continuum robot trajectory to a `softjoint_trajectory_controller` that can execute it on a robot.

## `gamepad_controller`

A continuum robot can be controlled by gamepad controller through a `feed_forward_controller`.
Each segement of the robot is controlled by one joystick.

[Pygame](https://pygame.org/) is required in order to handle the controller input.
