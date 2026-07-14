import json
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from xair_msgs.msg import ActionIntent
from .validation import classify_action


class ExecutionLayer(Node):
    def __init__(self):
        super().__init__('execution_layer')
        self.sub = self.create_subscription(ActionIntent, '/action_intent', self.intent_callback, 10)
        self.robot_pub = self.create_publisher(String, '/robot_command', 10)
        self.event_pub = self.create_publisher(String, '/validation_event', 10)
        self.get_logger().info('Execution Layer started')

    def calculate_age_ms(self, msg):
        now = self.get_clock().now()
        created = rclpy.time.Time.from_msg(msg.header.stamp)
        return (now - created).nanoseconds / 1_000_000.0

    def intent_callback(self, msg):
        age_ms = self.calculate_age_ms(msg)
        decision = classify_action(age_ms, msg.validity_window_ms)

        event = {
            'intent_id': msg.intent_id,
            'action_type': msg.action_type,
            'age_ms': round(age_ms, 2),
            'validity_window_ms': msg.validity_window_ms,
            'decision': decision
        }

        event_msg = String()
        event_msg.data = json.dumps(event)
        self.event_pub.publish(event_msg)

        if decision == 'EXECUTE':
            command = {
                'intent_id': msg.intent_id,
                'action_type': msg.action_type,
                'target_x': msg.target_pose.position.x,
                'target_y': msg.target_pose.position.y
            }
            out = String()
            out.data = json.dumps(command)
            self.robot_pub.publish(out)
            self.get_logger().info(
                f'EXECUTE intent={msg.intent_id[:8]} action={msg.action_type} '
                f'age={age_ms:.1f}ms <= {msg.validity_window_ms:.1f}ms'
            )
        else:
            self.get_logger().warn(
                f'REVOKE intent={msg.intent_id[:8]} action={msg.action_type} '
                f'age={age_ms:.1f}ms > {msg.validity_window_ms:.1f}ms'
            )


def main(args=None):
    rclpy.init(args=args)
    node = ExecutionLayer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()
