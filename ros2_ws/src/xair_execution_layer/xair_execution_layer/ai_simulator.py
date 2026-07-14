import time
import uuid
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose
from xair_msgs.msg import ActionIntent


class AISimulator(Node):
    def __init__(self):
        super().__init__('ai_simulator')
        self.publisher = self.create_publisher(ActionIntent, '/action_intent', 10)

        self.declare_parameter('scenario', 'mixed')
        self.declare_parameter('publish_period_sec', 1.0)
        self.declare_parameter('validity_window_ms', 500.0)

        self.scenario = self.get_parameter('scenario').value
        self.publish_period_sec = float(self.get_parameter('publish_period_sec').value)
        self.validity_window_ms = float(self.get_parameter('validity_window_ms').value)
        self.counter = 0

        self.timer = self.create_timer(self.publish_period_sec, self.publish_intent)
        self.get_logger().info(
            f'AI Simulator started | scenario={self.scenario}, validity_window_ms={self.validity_window_ms}'
        )

    def delay_for_scenario(self):
        if self.scenario == 'execute':
            return 0.15
        if self.scenario == 'revoke':
            return 0.85
        return [0.10, 0.25, 0.75, 0.20, 0.90, 0.30][self.counter % 6]

    def action_for_counter(self):
        return ['MOVE_TO', 'STOP', 'RESUME'][self.counter % 3]

    def make_pose(self):
        pose = Pose()
        pose.position.x = float((self.counter % 3) + 1)
        pose.position.y = 0.0
        pose.position.z = 0.0
        pose.orientation.w = 1.0
        return pose

    def publish_intent(self):
        msg = ActionIntent()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'ai_decision_frame'
        msg.intent_id = str(uuid.uuid4())
        msg.action_type = self.action_for_counter()
        msg.validity_window_ms = self.validity_window_ms
        msg.target_pose = self.make_pose()

        delay = self.delay_for_scenario()

        self.get_logger().info(
            f'Created intent {msg.intent_id[:8]} action={msg.action_type} '
            f'validity={msg.validity_window_ms:.0f}ms artificial_delay={delay*1000:.0f}ms'
        )

        time.sleep(delay)
        self.publisher.publish(msg)

        self.get_logger().info(f'Published intent {msg.intent_id[:8]}')
        self.counter += 1


def main(args=None):
    rclpy.init(args=args)
    node = AISimulator()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()
