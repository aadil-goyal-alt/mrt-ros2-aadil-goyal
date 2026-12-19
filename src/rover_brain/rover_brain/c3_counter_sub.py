import rclpy
from rclpy.node import Node

from std_msgs.msg import Int16

from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy


class CounterSubscriber(Node):

    def __init__(self):
        super().__init__('counter_sub')

        qos_profile = QoSProfile(
            reliability=ReliabilityPolicy.RELIABLE,
            history=HistoryPolicy.KEEP_LAST,
            depth=10
        )

        self.create_subscription(
            Int16,
            'counter',
            self.listener_callback,
            qos_profile
        )

        self.last_number = None
        self.missing = 0

        self.create_timer(30, self.timer_callback)

    def listener_callback(self, msg):
        num = msg.data
        if not self.last_number or self.last_number >= num:
            self.last_number = num
            return

        self.missing += num - self.last_number - 1
        self.last_number = num
        # self.get_logger().info('I heard: "%s"' % msg.data)

    def timer_callback(self):
        self.get_logger().info(f"Number of nums missed by pub: {self.missing}")


def main(args=None):
    rclpy.init(args=args)

    rclpy.spin(CounterSubscriber())

    rclpy.shutdown()


if __name__ == '__main__':
    main()

