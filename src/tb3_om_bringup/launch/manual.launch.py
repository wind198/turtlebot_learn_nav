import os
import sys

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

sys.path.append(os.path.dirname(__file__))
from config_resolver import (
    bridge_config_file,
    config_launch_argument_items,
    declare_config_launch_arguments,
    layered_param_files,
    validate_config_root,
)


def launch_setup(context, *_args, **_kwargs):
    validate_config_root(context)
    config_args = dict(config_launch_argument_items(context))
    control_params = layered_param_files(context, "control.yaml")
    bridge_fallback = os.path.join(
        get_package_share_directory("tb3_om_gz_sim"),
        "config",
        "bridge.yaml",
    )
    sim_args = {**config_args, "bridge_config": bridge_config_file(context, bridge_fallback)}
    return [
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(get_package_share_directory("tb3_om_gz_sim"), "launch/sim.launch.py")
            ),
            launch_arguments=sim_args.items(),
        ),
        Node(
            package="tb3_om_cmd_mux",
            executable="cmd_mux",
            parameters=control_params,
            output="screen",
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(get_package_share_directory("tb3_om_teleop"), "launch/keyboard.launch.py")
            )
        ),
    ]


def generate_launch_description():
    return LaunchDescription([
        *declare_config_launch_arguments(),
        OpaqueFunction(function=launch_setup),
    ])
