import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def include(pkg, relpath):
    return IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory(pkg), relpath)
        )
    )


def generate_launch_description():
    return LaunchDescription([
        include("tb3_om_gz_sim", "launch/sim.launch.py"),
        Node(
            package="tb3_om_cmd_mux",
            executable="cmd_mux",
            name="tb3_om_cmd_mux",
            parameters=[{"default_mode": "MANUAL"}],
            output="screen",
        ),
        Node(
            package="tb3_om_mission_manager",
            executable="mission_manager",
            name="tb3_om_mission_manager",
            output="screen",
        ),
        include("tb3_om_navigation", "launch/navigation.launch.py"),
    ])
