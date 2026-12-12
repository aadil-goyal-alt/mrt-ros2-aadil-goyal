
from rover_interfaces.srv import SetMode

import rclpy
from rclpy.node import Node

from std_msgs.msg import String


class ModeServer(Node):

    def __init__(self):
        super().__init__('mode_server')

        self.mode = "Automatic"
        self.srv = self.create_service(SetMode, 'set_mode', self.set_mode_callback)

        self.publisher_ = self.create_publisher(String, 'mode', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)


    def set_mode_callback(self, request, response):
        self.mode = request.mode

        response.success = True
        response.message = f"Mode set to {self.mode}"

        self.get_logger().info(f'Incoming request: {request.mode}')

        return response


    def timer_callback(self):
        msg = String()
        msg.data = self.mode

        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')


def main(args=None):
    rclpy.init(args=args)

    mode_server = ModeServer()

    rclpy.spin(mode_server)

    rclpy.shutdown()


if __name__ == '__main__':
    main()

