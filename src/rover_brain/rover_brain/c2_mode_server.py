
from rover_interfaces.srv import SetMode

import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32
from std_msgs.msg import String
from geometry_msgs.msg import Twist, Vector3


class ModeServer(Node):

    def __init__(self):
        super().__init__('mode_server')

        self.allowed_modes = [
            "SAFE",
            "IDLE",
            "MANUAL",
            "AUTONOMOUS",
        ]

        # \set_mode service provider
        self.mode = self.allowed_modes[1]
        self.srv = self.create_service(SetMode, 'set_mode', self.set_mode_callback)

        # \mode topic publisher
        self.mode_publisher_ = self.create_publisher(String, 'mode', 10)
        self.timer = self.create_timer(0.5, self.timer_callback)

        # \mode topic publisher
        self.cmd_vel_publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)

        # \battery topic listener
        self.battery_level = None
        self.create_subscription(
            Float32,
            'battery',
            self.battery_listener_callback,
            10
        )

        # \cmd_vel topic listener
        self.vel_timeout_timer = self.create_timer(0.5, self.vel_timeout_timer_callback)
        self.create_subscription(
            Twist,
            'cmd_vel',
            self.cmd_vel_listener_callback,
            10
        )



    def set_mode_callback(self, request, response):
        if self.check_req(request.mode):
            self.mode = request.mode
            response.success = True
            response.message = f"Request Accepted! Mode set to {self.mode}"

            if request.mode == self.allowed_modes[2]:
                self.cmd_vel_listener_callback()
        else:
            response.success = False
            response.message = f"Invalid Request! Mode remains at {self.mode}"

        # self.get_logger().info(f'Incoming request: {request.mode}')

        return response


    def check_req(self, new_mode):
        allowed = self.allowed_modes
        curr_mode = self.mode

        if new_mode not in allowed:
            return False
        
        if new_mode == curr_mode:       # Already at that mode
            return False

        if new_mode == allowed[0]:      # any to SAFE
            return True

        if curr_mode == allowed[1]:     # IDLE to any
            return True

        if curr_mode == allowed[2] and new_mode == allowed[3]:      # MANUAL to AUTONOMOUS
            return True

        if curr_mode == allowed[3] and new_mode == allowed[2]:      # AUTONOMOUS to MANUAL
            return True

        if (
            self.battery_level and 
            self.battery_level > 15 and 
            curr_mode == allowed[0] and 
            new_mode == allowed[1]
        ):                                  # SAFE to IDLE
            return True


        return False        # any other case


    def timer_callback(self):
        msg = String()
        msg.data = self.mode

        self.mode_publisher_.publish(msg)


    def battery_listener_callback(self, battery):
        # self.get_logger().info(f'Battery now at {battery.data}')
        self.battery_level = battery.data

        if self.mode == self.allowed_modes[0]:
            return

        if battery.data < 10.0:
            self.get_logger().info(f'Battery less than 10, switching to {self.allowed_modes[0]}')
            self.mode = self.allowed_modes[0]


    def cmd_vel_listener_callback(self, vel=None):
        self.get_logger().info(f'Received cmd_vel {vel}')
        self.vel_timeout_timer.cancel()

        if self.mode == self.allowed_modes[2]:
            self.vel_timeout_timer = self.create_timer(0.5, self.vel_timeout_timer_callback)


    def vel_timeout_timer_callback(self):
        if self.mode != self.allowed_modes[2]:
            return

        self.get_logger().info(rf'Received no msg on the topic \cmd_vel, switching to {self.allowed_modes[0]} and publishing Zero Twist onto \cmd_vel')
        self.mode = self.allowed_modes[0]

        linear = Vector3(x=5, y=0, z=0)
        # linear.x = 0.0
        # linear.y = 0.0
        # linear.z = 0.0

        msg = Twist()
        msg.linear = linear

        self.cmd_vel_publisher_.publish(msg)



def main(args=None):
    rclpy.init(args=args)

    mode_server = ModeServer()
    rclpy.spin(mode_server)

    rclpy.shutdown()


if __name__ == '__main__':
    main()

