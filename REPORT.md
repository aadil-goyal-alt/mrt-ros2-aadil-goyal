
[Link to yt vid containing the Task 2 driving vid](https://youtu.be/2PJOqYeR648)

# Hi

This is my Report for MRT Assignment 2.

<br><br>

# Task 1

Here is the rqt_graph screenshot when everything is running

![Task 1 RqtGraph](media/Task1_rqt_graph.png)


<br><br>

# Task 2

1) Fill in th Blanks

```
[teleop node] --(topic: "\cmd_vel", type: geometry_msgs/msg/Twist)--> 
[ ros_gz_bridge node ] --(gz topic: "/cmd_vel", type: gz.msgs.Twist)--> [ DiffDrive plugin ] --> wheels spin
```


2) The DiffDrive Plugin actually moves the wheels.\
It is listening to the cmd_vel topic


3) Assuming that you are talking about "bridge_parameters.yaml", This is what i have written
![Task 2 Bridge Config File Screenshot](media/Task2_bridge_config_file.png)

We are basically telling ros_gz_bridge to link which topics together\
First we tell it to link ros topic clock and gz topic clock and their respective types, then we specify the direction of the link. So in this case, gz handles the clock and ros follows that clock\
Similarly joint_states, odom and tf are linked similarly and have the direction of gz to ros\
cmd_vel on the other hand has the direction of ros to gz because we (with the help of teleop) send msgs from ros to gz to control the rover.\

cmd_vel is ros to gz because we give the input via ros (teleop_keyboard) and gz reads this\
odom on the other hand is calculated by gz depending on what cmd_vel is, so gz publishes it\
Hence both of them have opposite directions.


4) The robot_state_publisher reads from its robot_description parameter and joint_states topic, and converts this info into TF transforms.


5) gz handles its own simulation clock which is different from the computer's clock. It can slow down and speed up if the physics is heavy. It can also be paused. Bridging both of their clocks and letting gz publish on \clock ensures that both use the same clock and dont go out of sync.

<br>

Looking at both the ROS and GZ topics side by side

<p align="center">
    <img src="media/Task2_ros_topics.png" alt="Task 2 ROS Topics" width="48%" />
    <img src="media/Task2_gz_topics.png" alt="Task 2 GZ Topics" width="48%" />
</p>

We can notice that clock, cmd_vel, joint_states, odom, tf are the common topics between the two\
These are also the topics that are in the bridge config file

<br>

Here is the rqt_graph screenshot when everything is running

![Task 2 RQT Graph](media/Task2_rqt_graph.png)


<br><br>

# Task 3

### C1: The Mystery Hang
I am not sure what I am supposed to draw, but I just did a ctrl+click on the call function and it said `.. warning:: Do not call this method in a callback, or a deadlock or timeout may occur.`\
I googled the exact wording and found 
[documentation](https://docs.ros.org/en/iron/How-To-Guides/Sync-Vs-Async.html) 
regarding the same saying to be craeful while making synchronous service calls, they instead recommended other ways out of which the callback one worked so i kept that\
Now it has "MutuallyExclusiveCallbackGroup" so callbacks inside the same group cant call each other but other than that they are free to do whatever they want!

<br>

### C2: Safety Modes
I am not sure what pass/fail means in this case, whether it means the outputs success or whether the rover did the right thing.

Which and why a task failed -
- T4 failed because i was checking \battery instead of \cmd_vel
- T5 failed because i was not checking for MANUAL mode

What output it give for every test

T1:\
![T1 image](media/Task3_C2_T1.png)

T2:\
![T2 image](media/Task3_C2_T2.png)

T3:\
![T3 image](media/Task3_C2_T3.png)

T4:\
![T4 image](media/Task3_C2_T4.png)\
(by the log timestamps we can see that it is approx 0.5 secs)

T5:\
![T5 image](media/Task3_C2_T5.png)\
You gotta trust me that this screenshot was taken after 5 secs

T6:\
![T6 image](media/Task3_C2_T6.png)

T7:\
![T7 image](media/Task3_C2_T7.png)

T8:\
![T8 image](media/Task3_C2_T8.png)

T9:\
![T9 image](media/Task3_C2_T9.png)


<br>

### C3: Lost in Transmission

I expected it to be like 0 loss in RELIABLE and about 300 messages lost in BEST_EFFORT\
but it turned out to be zero in both because of "middleware" and Fast DDS. Because of them, the msg is not sent via packets but sent via shared memory when both nodes are on the same computer. However if this was off, we would have gotten the result that i was hoping for


If I set publisher to BEST_EFFORT and sub to RELIABLE, I get the following errors on the pub and sub side respectively
```
[WARN] [1797711503.177752601] [counter_sub]: New publisher discovered on topic 'counter', offering incompatible QoS. No messages will be received from it. Last incompatible policy: RELIABILITY

[WARN] [1797711503.177752601] [counter_sub]: New publisher discovered on topic 'counter', offering incompatible QoS. No messages will be received from it. Last incompatible policy: RELIABILITY
```
And actually no messages are received by the sub


<br>

### C4: Bug Hunt
As soon as I ran the launch command, I see this error message
```
[battery_sensor-1] [WARN] [1797712688.309208757] [battery_sensor]: New subscription discovered on topic 'battery', requesting incompatible QoS. No messages will be sent to it. Last incompatible policy: RELIABILITY
[health_monitor-2] [WARN] [1797712688.387524839] [health_monitor]: New publisher discovered on topic 'battery', offering incompatible QoS. No messages will be received from it. Last incompatible policy: RELIABILITY
```
which i recognise because of c3, so i made it so that health_monitor also uses the sensor_qos that battery_sensor uses


Next I ran echo on the battery topic, the battery decreased by 1 every msg. So I check its freq using hz and it comes to 2\
So that makes sense and nothings wrong here


Next I ran echo on health_status topic, It gave no output ever. Something seriously wrong here\
(I actually had no clue what was wrong, had to take ai help :( )
Running node info on health_monitor we see that it is a subscriber to \clock, which shouldnt be the case\
Going to the launch file, use_sim_time is true for health_node. After removing that parameter

Next I run echo on cmd_vel_raw topic and that gives a constant x=0.4 twist. So i echo cmd_vel topic, but that doesnt even exit. That seems wrong.
So now i run node info on the speed_limiter node, that shows that it is subscribed to \rover\health_status and publishes to \rover\cmd_vel. This must be the problem
Inside the launch file, speed_limiter has a namespace which must have been causing this issue.
Now cmd_vel was working with the right Twist (0.2 below 30 and 0 below 15)

I feel like the pkg now works properly, so i think these are all the bugs.

<br>

### C5: Waypoint Driver
How my node decides how much to steer:\
I first calculate get the curr_position, target_position and calculate the distance. Similarly i get the current yaw, required yaw and the delta\
Next I check if the mod of delta_yaw is large, if yes then i set the angular velocity to the max, else i make it a linear function that decreases as delta approaches zero\
I do a similar thing for linear speed\
Now to make it so that the rover first turns and then starts its linear motion, i decrease the max_linear_speed by a factor of 3 if delta_yaw is large.\

For target behind the rover, I made it so that facing the target is important so it first turns 180 degrees and then moves towards it.\
The factor of 3 thingy makes it super smooth too.

Here is a [video](https://youtu.be/vLeLi5XGOQs) of the working rover


