import rclpy
from rclpy.node import Node

from std_msgs.msg import Int16

from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy

class CounterPublisher(Node):

    def __init__(self):
        super().__init__('counter_pub')

        qos_profile = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            history=HistoryPolicy.KEEP_LAST,
            depth=10
        )

        self.publisher_ = self.create_publisher(Int16, 'counter', qos_profile)
        timer_period = 1/100    # (1/frequesncy)
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 1

    def timer_callback(self):
        msg = Int16()
        msg.data = self.i
        self.publisher_.publish(msg)
        # self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1


def main(args=None):
    rclpy.init(args=args)

    rclpy.spin(CounterPublisher())

    rclpy.shutdown()


if __name__ == '__main__':
    main()

