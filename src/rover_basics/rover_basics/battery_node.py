# Copyright 2016 Open Source Robotics Foundation, Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32


class BatteryNode(Node):

    def __init__(self):
        super().__init__('battery_node')
        self.publisher_ = self.create_publisher(Float32, 'battery', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

        from rcl_interfaces.msg import ParameterDescriptor

        my_parameter_descriptor = ParameterDescriptor(description='This describes how fast the battery drains (how many % points per 10 secs)')
        self.declare_parameter('drain_rate', 1.0, my_parameter_descriptor)

        self.i = 0
        self.battery_level = 100.0

    def timer_callback(self):
        self.i += 1

        if self.i % 20 == 0 and self.battery_level > 0:
            drain_rate = self.get_parameter('drain_rate').get_parameter_value().double_value
            self.battery_level -= drain_rate

            if self.battery_level < 0:
                self.battery_level = 0.0

        msg = Float32()
        msg.data = self.battery_level

        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)



def main(args=None):
    rclpy.init(args=args)

    battery_node = BatteryNode()
    rclpy.spin(battery_node)

    battery_node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
