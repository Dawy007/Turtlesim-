from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtle_controller',
            executable='shape_Node',
            name='shape_node',
            output='screen',
            emulate_tty=True
        ),
        Node(
            package='turtle_controller',
            executable='turtle_Commander',
            name='turtle_commander',
            output='screen'
        ),
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='turtlesim_node',
            output='screen'
        ),
    ])
