# Mobile Robotics - Lab 1 (Introduction to ROS 2)

Salman Al Ghifary, 5024221003

Repo ini berisi workspace `mobile_robotics_ws` dengan package `lab1_turtle` dan file hasil Lab 1 di folder `answer/`:

- `answer/lab1_5024221003.mp4` - rekaman Checkpoint 1 dan Checkpoint 2
- `answer/lab1_rqt_graph.png` - graph rqt_graph dengan node `ros2 topic echo` terlihat
- `answer/lab1_answers.md` - jawaban tujuh pertanyaan
- `src/lab1_turtle/` - package `lab1_turtle` (`circle_driver` node)

## Sources

These are the sources I used while working on Lab 1 and what I took from each. Everything not listed here is my own work.

### Handout and ROS 2 documentation

- Lab 1 - Introduction to ROS 2 handout (Muhtadin, Mobile Robotics ITS, `Lab1_Intro_to_ROS2_v2.pdf`): the lab procedure, all commands, the checkpoints, the `circle_driver.py` listing and the seven questions.
- ROS 2 Humble documentation, "Understanding nodes", "Understanding topics", "Understanding services", "Understanding parameters", "Understanding actions" (docs.ros.org/en/humble/): reference for the concepts in the answers, like publish/subscribe, service vs action, and parameter declaration.
- ROS 2 Humble documentation, "Creating a workspace", "Creating a package" and "Using colcon build --symlink-install": how the overlay in `mobile_robotics_ws` is laid out, what `--symlink-install` does for Python packages, and why `source install/setup.bash` is needed in every new terminal.
- turtlesim package docs and source (`ros_tutorials`, github.com/ros/ros_tutorials): checking the topic, service and action names of `turtlesim_node`.
- rqt_graph docs and source (`ros_visualization/rqt_graph`, github.com/ros-visualization/rqt_graph): understanding the `Nodes/Topics (all)` selector, the Refresh button, and the Debug checkbox (option `quiet_check_box`) that hides nodes starting with `_` such as `/_ros2cli_<pid>`.
- `geometry_msgs/msg/Twist` definition from `ros2 interface show geometry_msgs/msg/Twist`: the six fields used in Question 3.

### Forums

- ROS Answers (answers.ros.org) threads about "No executable found" after `ros2 run`: used to cross-check the causes in Question 7 (overlay not sourced, missing `console_scripts` entry, or not rebuilt after editing).

### Repositories

- github.com/ros/ros_tutorials (turtlesim): reference for how `turtlesim_node` behaves, including the pose publish rate.
- github.com/ros-visualization/rqt_graph: reference for how the node graph is built and what the toolbar options do.

### AI assistance

- CodeBuddy (AI coding assistant, DeepSeek model, in the OpenCode harness): helped me set up and fix the Ubuntu 22.04 / ROS 2 Humble environment under WSL, fix the rqt_graph display options, write the screen recording and screenshot scripts, and draft the wording of `lab1_answers.md` and this README. I ran all commands on my own laptop, checked the results against the running system, and reviewed the final answers.

### Tools on my laptop

- Ubuntu 22.04 on WSL 2 with ROS 2 Humble.
- `ros2` CLI (Humble), `colcon`, `turtlesim`, `rqt_graph`.
- `ffmpeg` for screen recording, `xterm`, `xdotool`, `xwd`/ImageMagick for screenshots, `tesseract` for checking that text in the recording is readable.
