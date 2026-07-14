import json
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class RobotController(Node):
    def __init__(self):
        super().__init__('robot_controller')
        self.sub = self.create_subscription(String, '/robot_command', self.command_callback, 10)
        self.get_logger().info('ROS-only simulated robot controller started')

    def command_callback(self, msg):
        try:
            cmd = json.loads(msg.data)
        except Exception:
            cmd = {'raw': msg.data}
        self.get_logger().info(f'ROBOT RECEIVED VALIDATED COMMAND: {cmd}')


def main(args=None):
    rclpy.init(args=args)
    node = RobotController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()
