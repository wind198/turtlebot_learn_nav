from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package="teleop_twist_keyboard",
            executable="teleop_twist_keyboard",
            name="tb3_om_keyboard",
            prefix="xterm -e",
            remappings=[("/cmd_vel", "/teleop/cmd_vel")],
            output="screen",
        )
    ])
