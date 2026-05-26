import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import GroupAction, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import SetRemap


def generate_launch_description():
    nav_share = get_package_share_directory("tb3_om_navigation")
    nav2_share = get_package_share_directory("nav2_bringup")
    params = os.path.join(nav_share, "config", "nav2_params.yaml")
    return LaunchDescription([
        GroupAction([
            SetRemap(src="/cmd_vel", dst="/nav2/cmd_vel"),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(nav2_share, "launch", "navigation_launch.py")
                ),
                launch_arguments={
                    "use_sim_time": "true",
                    "params_file": params,
                }.items(),
            ),
        ])
    ])
