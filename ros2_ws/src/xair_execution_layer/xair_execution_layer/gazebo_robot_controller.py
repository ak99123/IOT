import json
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist


class GazeboRobotController(Node):
    def __init__(self):
        super().__init__('gazebo_robot_controller')
        self.sub = self.create_subscription(String, '/robot_command', self.command_callback, 10)
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.stop_timer = None
        self.get_logger().info('Gazebo Robot Controller started. Publishing validated commands to /cmd_vel')

    def publish_twist(self, linear_x=0.0, angular_z=0.0):
        msg = Twist()
        msg.linear.x = float(linear_x)
        msg.angular.z = float(angular_z)
        self.cmd_pub.publish(msg)

    def schedule_stop(self, seconds=0.8):
        if self.stop_timer is not None:
            self.stop_timer.cancel()
        self.stop_timer = self.create_timer(seconds, self.stop_once)

    def stop_once(self):
        self.publish_twist(0.0, 0.0)
        self.get_logger().info('Robot stopped')
        if self.stop_timer is not None:
            self.stop_timer.cancel()
            self.stop_timer = None

    def command_callback(self, msg):
        try:
            cmd = json.loads(msg.data)
        except Exception:
            self.get_logger().error(f'Invalid robot command: {msg.data}')
            return

        action = cmd.get('action_type', 'STOP')

        if action == 'MOVE_TO':
            self.publish_twist(0.20, 0.0)
            self.get_logger().info('ROBOT EXECUTES MOVE_TO -> /cmd_vel linear.x=0.20')
            self.schedule_stop(0.8)

        elif action == 'STOP':
            self.publish_twist(0.0, 0.0)
            self.get_logger().info('ROBOT EXECUTES STOP -> /cmd_vel zero')

        elif action == 'RESUME':
            self.publish_twist(0.12, 0.0)
            self.get_logger().info('ROBOT EXECUTES RESUME -> /cmd_vel linear.x=0.12')
            self.schedule_stop(0.8)

        else:
            self.get_logger().warn(f'Unknown action_type={action}. Stopping robot.')
            self.publish_twist(0.0, 0.0)


def main(args=None):
    rclpy.init(args=args)
    node = GazeboRobotController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.publish_twist(0.0, 0.0)
    node.destroy_node()
    rclpy.shutdown()
