# Hey There

This is my submissiion for the MRT Assignment 2!

This readme contains details regarding how to reproduce each task

<br><br>

# Setup

First of all Clone this repo
`git clone https://github.com/aadil-goyal-alt/mrt-ros2-aadil-goyal.git`

Now open the folder in a terminal and run `rosdep install -i --from-path src --rosdistro jazzy -y` to install all the dependencies

Now build the files using `colcon build`

Follow the following steps to setup a new terminal (Repeat these steps for every new terminal)

1) Open the repo in the terminal

2) Source ros2: `source /opt/ros/jazzy/setup.bash`

3) Source this repo `source install/setup.bash`

<br><br>

# Task 1

1) To get all the nodes running (batter_node and mode_server) run the following commmand \
`ros2 launch rover_basics bringup.launch.py` \
Now you can see the current mode and battery percentage

2) Run this command in a new terminal (do not forget to setup the new terminal) to set the mode to "manual" \
`ros2 service call /set_mode rover_interfaces/srv/SetMode "{mode: ’MANUAL’}"` \
The mode will now change to manual

3) Now run this command to increase the drain rate \
`ros2 param set /battery_node drain_rate 5.0 ` \
You will notice that now the battery decreases by 5 insated of 1


Below attached is also the rqt_graph for when everything is running
![Task 1 Rqt Graph](media/Task1_rqt_graph.png)


(ros2 topic echo \battery and \mode is being run)

<br><br>

# Task 2

1) Run the following command to view the model in rviz2 \
`ros2 launch rover_description display.launch.py`

2) Now to view the model in gz run \
`ros2 launch rover_gazebo gazebo_model.launch.py`

3) Now to control the rover, run this (in a new terminal) \
`ros2 run teleop_twist_keyboard teleop_twist_keyboard` \
Now press "I" while focusing the teleop terminal and you will see that the rover begins to move forward. \
For more controls read what is written on the teleop terminal

You can also view [this video](https://youtu.be/2PJOqYeR648) for a demo of me driving the rover (and crashing into a boulder)

Following is the rqt_graph for when both gz and teleop is running
![Task 2 Rqt Graph](media/Task2_rqt_graph.png)


<br><br>

# Task 3

### C1: The Mystery Hang

1) First start both the nodes using `ros2 run rover_brain mode_server` and `ros2 run rover_brain health_node`

2) Now, run any of the two commands, both should respond positively!

    i) `ros2 service call /set_mode rover_interfaces/srv/SetMode "{mode: MANUAL}"`

    ii) `ros2 service call /set_mode rover_interfaces/srv/SetMode "{mode: AUTONOMOUS}"`

<br>

### C2: Safety Modes

1) Firstly open 5 terminals and source all of them

2) Start publishing battery `ros2 topic pub -r 2 /battery std_msgs/msg/Float32 "{data: 50.0}"` in the first one and cmd_vel `ros2 topic pub -r 10 /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.2}}"` in the second

3) In the third run the mode_server node `ros2 run rover_brain mode_server_c2`

4) In the fourth listen to the mode topic `ros2 topic echo /mode`

5) Now you can tweak different things to simulate different situations. Also use the fifth terminal to call set_mode services `ros2 service call /set_mode rover_interfaces/srv/SetMode "{mode: MY_MODE}"`


<br>

### C3: Lost in Transmission

Due to Fast DDS, we are not able to recreate the situtation the questions wants, so I see no point in explaining how to run this part\
However if you still want to do it, then run both counter_pub_c3 and counter_sub_c3 in different terminals and wait more than 30 secs


<br>

### C4: Bug Hunt

Not sure how you are going to run it when the files dont exist in this repo\
But if you really want to then head over to [this repo](https://github.com/omeganebula4/rover_power_guard), clone it, build it and then fix the bugs as stated in report.md, then run the launch file and echo all the topics. 


<br>

### C5: Waypoint Driver

1) First run `ros2 launch rover_gazebo gazebo_model.launch.py`

2) Now in another terminal run `ros2 run rover_brain waypoint_driver_c5`

