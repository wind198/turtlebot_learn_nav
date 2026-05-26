import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(get_package_share_directory("tb3_om_gz_sim"), "launch/sim.launch.py")
            )
        ),
        Node(
            package="tb3_om_cmd_mux",
            executable="cmd_mux",
            parameters=[{"default_mode": "MANUAL"}],
            output="screen",
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(get_package_share_directory("tb3_om_teleop"), "launch/keyboard.launch.py")
            )
        ),
    ])
