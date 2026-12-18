
import rclpy
from rclpy.node import Node

from rclpy.executors import MultiThreadedExecutor
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup

from std_srvs.srv import Trigger
from rover_interfaces.srv import SetMode


class HealthNode(Node):
    def __init__(self):
        super().__init__('health_node')
        self.create_service(Trigger, '/self_check', self.on_check)

    def on_check(self, request, response):
        response.success = True
        response.message = 'all systems ok'
        return response


class ModeServer(Node):
    def __init__(self):
        super().__init__('mode_server')
        self.mode = 'IDLE'

        mode_server_group = MutuallyExclusiveCallbackGroup()

        self.check_client = self.create_client(Trigger, '/self_check', callback_group=mode_server_group)
        self.create_service(SetMode, '/set_mode', self.on_set_mode)


    def on_set_mode(self, request, response):
        if request.mode == 'AUTONOMOUS':
            result = self.check_client.call(Trigger.Request())

            if not result.success:
                response.success = False
                response.message = 'self check failed'
                return response

        self.mode = request.mode
        response.success = True 
        response.message = f'mode is now {self.mode}'
        return response



def main_health():          # entry point: health_node
    rclpy.init()
    rclpy.spin(HealthNode())

    rclpy.shutdown()

def main_mode():            # entry point: mode_server
    rclpy.init()
    node = ModeServer()
    executor = MultiThreadedExecutor()
    executor.add_node(node)

    executor.spin()

    rclpy.shutdown()

