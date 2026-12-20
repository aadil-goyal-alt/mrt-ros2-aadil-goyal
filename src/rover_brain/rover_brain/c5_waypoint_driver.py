
import rclpy
from rclpy.node import Node

from nav_msgs.msg import Odometry
from geometry_msgs.msg import Twist, Vector3

import math

TARGETS = [
    (2, 0),
    (2, 2),
    (0, 2),
    (0, 0),
]

MAX_SPEED = 0.5
MAX_TURN_RATE = 1.0

LINEAR_CUT_OFF = 0.5
ANGULAR_CUT_OFF = math.pi/18

class WaypointDriver(Node):
    def __init__(self):
        super().__init__('waypoint_driver')

        self.curr_target_index = 0

        # \battery topic listener
        self.odom: Odometry = None
        self.create_subscription(
            Odometry,
            'odom_gt',              # instead of odom because of what rushing and ojas said in group
            self.odom_listener_callback,
            10
        )

        # \cmd_vel topic publisher
        timer_period = 1/10         # 10 msgs per sec
        self.cmd_vel_timer = self.create_timer(timer_period, self.cmd_vel_timer_callback)
        self.cmd_vel_publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)



    def odom_listener_callback(self, odom):
        self.odom = odom

    def cmd_vel_timer_callback(self):
        msg = Twist(
            linear=Vector3(
                x=0.0,
                y=0.0,
                z=0.0,
                ),
            angular=Vector3(
                x=0.0,
                y=0.0,
                z=0.0,
            )
        )

        if not self.odom:
            self.cmd_vel_publisher_.publish(msg)
            return

        if self.curr_target_index >= len(TARGETS):
            self.cmd_vel_publisher_.publish(msg)
            return


        curr_p = self.odom.pose.pose.position
        target_p = TARGETS[self.curr_target_index]

        dist = math.sqrt((curr_p.x - target_p[0])**2 + (curr_p.y - target_p[1])**2)

        q = self.odom.pose.pose.orientation
        yaw = math.atan2(2*(q.w*q.z + q.x*q.y), 1 - 2*(q.y*q.y + q.z*q.z))

        req_yaw = math.atan2(
            target_p[1] - curr_p.y,
            target_p[0] - curr_p.x,
        )

        delta_yaw = req_yaw - yaw

        max_linear_speed = MAX_SPEED/3

        if delta_yaw > math.pi:
            delta_yaw -= 2 * math.pi
        if delta_yaw < -math.pi:
            delta_yaw += 2 * math.pi

        if dist < 0.1:
            self.get_logger().info(f'Reached point {self.curr_target_index}\nCurrent Position is {curr_p}')
            self.curr_target_index += 1

            self.cmd_vel_publisher_.publish(msg)
            return


        if delta_yaw > ANGULAR_CUT_OFF:
            msg.angular.z = MAX_TURN_RATE
        elif delta_yaw < -ANGULAR_CUT_OFF:
            msg.angular.z = -MAX_TURN_RATE
        else:
            msg.angular.z = delta_yaw / ANGULAR_CUT_OFF * MAX_TURN_RATE
            max_linear_speed = MAX_SPEED


        if dist > LINEAR_CUT_OFF:
            msg.linear.x = max_linear_speed
        elif dist < -LINEAR_CUT_OFF:
            msg.linear.x = -max_linear_speed
        else:
            msg.linear.x = dist / LINEAR_CUT_OFF * max_linear_speed


        self.cmd_vel_publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    rclpy.spin(WaypointDriver())

    rclpy.shutdown()


if __name__ == '__main__':
    main()

