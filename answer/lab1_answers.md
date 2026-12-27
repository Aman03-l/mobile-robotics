# Lab 1 - Introduction to ROS 2

Name: Salman Al Ghifary
NRP: 5024221003
ROS 2: Humble on Ubuntu 22.04
ROS_DOMAIN_ID: 3

## 1. Subscribers, publishers and service servers of /turtlesim

Question: How many subscribers, publishers and service servers does /turtlesim have?

From `ros2 node info /turtlesim` I got 2 subscribers, 4 publishers and 13 service servers. The subscribers are `/parameter_events` and `/turtle1/cmd_vel`, the publishers are `/parameter_events`, `/rosout`, `/turtle1/color_sensor` and `/turtle1/pose`, and the services are `/clear`, `/kill`, `/reset`, `/spawn`, `/turtle1/set_pen`, `/turtle1/teleport_absolute`, `/turtle1/teleport_relative` plus six parameter services. It also has one action server, `/turtle1/rotate_absolute`.

## 2. Publish rate of /turtle1/pose and /turtle1/cmd_vel

Question: At approximately what rate does /turtle1/pose publish? Why does /turtle1/cmd_vel have no steady rate at all?

`ros2 topic hz /turtle1/pose` shows around 62.5 Hz. The simulator publishes the pose on every update tick even when nobody is listening. `/turtle1/cmd_vel` has no steady rate because it is an input topic, messages only appear when a publisher like teleop or `ros2 topic pub` sends them, so without a publisher there is nothing to measure.

## 3. Twist fields for a differential-drive robot

Question: A Twist message holds six numbers. A differential-drive robot on a flat floor can obey only two of them. Which two, and what physical property of the platform rules out linear.y?

A differential-drive robot can only use `linear.x` for moving forward/backward and `angular.z` for turning left/right. It is non-holonomic, the wheels can only roll in their own direction so the robot cannot move sideways. That is why `linear.y` is impossible.

## 4. What turtlesim knows about the echo subscriber

Question: The echo node vanishes from the graph the moment you press Ctrl+C, and turtlesim carries on publishing exactly as before. Explain what turtlesim knew about that subscriber, and what it had to do when the subscriber left.

Turtlesim did not know anything specific about that subscriber. In ROS 2 the publisher just sends messages to the topic and DDS takes care of matching subscribers, so turtlesim keeps no list of who is subscribed. When the echo node stopped, turtlesim did not have to do anything, the middleware dropped the connection and the pose kept being published at the same rate.

## 5. Action vs service for "navigate to the kitchen"

Question: Name the two capabilities an action provides that a service does not. Which of the four mechanisms would you use for the command "navigate to the kitchen", and why?

An action can give feedback while the goal is running and can be cancelled in the middle, while a service just waits until it finishes and gives one response. For "navigate to the kitchen" I would use an action because the robot takes a long time to get there, I want to see its progress and I might need to cancel the goal.

## 6. Editing circle_driver.py without rebuilding

Question: You edited circle_driver.py, re-ran ros2 run without rebuilding, and the change took effect. Why? What would have happened if lab1_turtle were an ament_cmake C++ package?

Because the build used `--symlink-install`, the executable in `install/` is only a symlink to the `.py` file in `src/`, so `ros2 run` runs the edited file directly without rebuilding. In an `ament_cmake` C++ package the code is compiled into a binary, so the change would not show up until I run `colcon build` again.

## 7. "No executable found" in a fresh terminal

Question: You open a fresh terminal and ros2 run lab1_turtle circle_driver fails with "No executable found". Give two different causes and the fix for each.

1. The overlay is not sourced in that terminal. A fresh shell only sees `/opt/ros/humble`, so `lab1_turtle` is not found; the fix is `source ~/mobile_robotics_ws/install/setup.bash` (or put that line in `~/.bashrc`).
2. The executable is not registered in `setup.py` `console_scripts` or the package has not been rebuilt after editing, so the entry point is missing from `install/`; the fix is to add the entry `circle_driver = lab1_turtle.circle_driver:main` and run `colcon build --symlink-install --packages-select lab1_turtle` again.

## Github Link
https://github.com/Aman03-l/mobile-robotics.git
