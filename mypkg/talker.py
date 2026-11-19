import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16


class Talker(Node):
    def __init__(self):
        super().__init__('talker')
        self.publisher = self.create_publisher(Int16, 'countup', 10)
        self.count = 0
        self.timer = self.create_timer(0.5, self.publish_count)

    def publish_count(self):
        msg = Int16()
        msg.data = self.count
        self.publisher.publish(msg)
        self.get_logger().info(f'Publish: {self.count}')
        self.count += 1


def main(args=None):
    rclpy.init(args=args)
    node = Talker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
