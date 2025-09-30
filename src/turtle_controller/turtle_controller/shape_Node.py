#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import threading


class ShapeNode(Node):
    def __init__(self):
        super().__init__('shape_node')
        self.publisher_ = self.create_publisher(String, 'shape_topic', 10)

        # Run input loop in a separate thread so ROS2 keeps spinning
        input_thread = threading.Thread(target=self.user_input_loop, daemon=True)
        input_thread.start()

    def user_input_loop(self):
        while rclpy.ok():
            shape = input("Enter shape (square, triangle, circle, star, stop, clear): ").strip().lower()
            if shape:
                self.send_shape(shape)

    def send_shape(self, shape):
        msg = String()
        msg.data = shape
        self.publisher_.publish(msg)
        #self.get_logger().info(f"Published shape: {shape}")


def main(args=None):
    rclpy.init(args=args)
    node = ShapeNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
