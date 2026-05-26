import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import AppendEnvironmentVariable, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    desc_share = get_package_share_directory("tb3_om_description")
    sim_share = get_package_share_directory("tb3_om_gz_sim")
    ros_gz_sim_share = get_package_share_directory("ros_gz_sim")

    world = os.path.join(sim_share, "worlds", "tb3_om_world.sdf")
    bridge_config = os.path.join(sim_share, "config", "bridge.yaml")

    return LaunchDescription([
        AppendEnvironmentVariable(
            name="GZ_SIM_RESOURCE_PATH",
            value=os.path.join(desc_share, "models"),
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(ros_gz_sim_share, "launch", "gz_sim.launch.py")
            ),
            launch_arguments={"gz_args": f"-r {world}"}.items(),
        ),
        Node(
            package="ros_gz_bridge",
            executable="parameter_bridge",
            name="tb3_om_bridge",
            parameters=[{"config_file": bridge_config}],
            output="screen",
        ),
    ])
