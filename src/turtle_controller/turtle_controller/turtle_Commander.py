#!/usr/bin/env python3

import math
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist
from std_srvs.srv import Empty



class TurtleCommander(Node):
    def __init__(self):
        super().__init__('turtle_commander')
        self.subscription = self.create_subscription(
            String,
            'shape_topic',
            self.shape_callback,
            10)
        self.publisher_ = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self._stop_requested = False
        self._movement_queue = []
        self._current_action = None
        self._timer = self.create_timer(0.1, self.movement_step)
        #self.get_logger().info("Turtle Commander Node has been started.")

    def shape_callback(self, msg):
        shape = msg.data
        #self.get_logger().info(f"Received shape: {shape}")
        if shape == "stop":
            self._stop_requested = True
            self._movement_queue.clear()
            self._current_action = None
            self.stop_turtle()
            return
        # Reset stop flag on any new command except 'stop'
        self._stop_requested = False
        self._movement_queue.clear()
        self._current_action = None
        if shape == "square":
            for _ in range(4):
                self._movement_queue.append(('forward', 2.0))
                self._movement_queue.append(('rotate', 90))
        elif shape == "triangle":
            self.clear_screen()
            for _ in range(3):
                self._movement_queue.append(('forward_normal', 2.0))
                self._movement_queue.append(('rotate_normal', 120))
        elif shape == "circle":
            self._movement_queue.append(('circle', 6.28))
        elif shape == "star":
            for _ in range(5):
                self._movement_queue.append(('forward', 2.0))
                self._movement_queue.append(('star_rotate', 144))
        elif shape == "clear":
            self.clear_screen()
        
        else:
            self.get_logger().info("Unknown shape received.")

    def movement_step(self):
        if self._stop_requested:
            self.stop_turtle()
            return
        if self._current_action is None and self._movement_queue:
            action, value = self._movement_queue.pop(0)
            if action == 'forward':
                twist = Twist()
                twist.linear.x = 2.0  # 2x speed
                self._current_action = {
                    'type': 'forward',
                    'remaining': value / 0.1 / 2.0,  # steps, adjust for speed
                    'twist': twist
                }
            elif action == 'rotate':
                twist = Twist()
                twist.angular.z = math.radians(90)  # 2x angular speed
                self._current_action = {
                    'type': 'rotate',
                    'remaining': value / 90.0 / 0.1,  # steps, adjust for speed
                    'twist': twist
                }
            elif action == 'circle':
                twist = Twist()
                twist.linear.x = 2.0  # 2x speed
                twist.angular.z = 2.0  # 2x angular speed
                self._current_action = {
                    'type': 'circle',
                    'remaining': value / 0.1 / 2.0,  # steps, adjust for speed
                    'twist': twist
                }
            elif action == 'star_rotate':
                twist = Twist()
                # For a perfect star, rotate 144 degrees at 2x speed (90 deg/sec)
                # Duration = 144/90 seconds
                twist.angular.z = math.radians(90)
                self._current_action = {
                    'type': 'star_rotate',
                    'remaining': (value / 90.0) / 0.1,  # steps for 144 deg at 90 deg/sec
                    'twist': twist
                }
            elif action == 'forward_normal':
                twist = Twist()
                twist.linear.x = 1.0  # normal speed
                self._current_action = {
                    'type': 'forward_normal',
                    'remaining': value / 0.1 / 1.0,  # steps
                    'twist': twist
                }
            elif action == 'rotate_normal':
                twist = Twist()
                twist.angular.z = math.radians(45)  # normal angular speed
                self._current_action = {
                    'type': 'rotate_normal',
                    'remaining': value / 45.0 / 0.1,  # steps
                    'twist': twist
                }
        if self._current_action:
            if self._current_action['remaining'] > 0:
                self.publisher_.publish(self._current_action['twist'])
                self._current_action['remaining'] -= 1
            else:
                self.stop_turtle()
                self._current_action = None

    def stop_turtle(self):
        twist = Twist()
        twist.linear.x = 0.0
        twist.angular.z = 0.0
        self.publisher_.publish(twist)
    
    def clear_screen(self):
        client = self.create_client(Empty, 'clear')
        while not client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for /clear service...')
        request = Empty.Request()
        future = client.call_async(request)
        future.add_done_callback(self.clear_screen_callback)

    def clear_screen_callback(self, future):
        self.get_logger().info('Screen cleared!')


# ROS2 node entry point


def main(args=None):
    rclpy.init(args=args)
    node = TurtleCommander()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()