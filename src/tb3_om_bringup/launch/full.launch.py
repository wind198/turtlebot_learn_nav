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
    merged_param_file,
    validate_config_root,
)


def launch_setup(context, *_args, **_kwargs):
    validate_config_root(context)
    control_params = layered_param_files(context, "control.yaml")
    config_args = dict(config_launch_argument_items(context))
    navigation_fallback = os.path.join(
        get_package_share_directory("tb3_om_navigation"),
        "config",
        "nav2_params.yaml",
    )
    nav_params = merged_param_file(
        context,
        "navigation.yaml",
        navigation_fallback,
        "navigation_merged.yaml",
    )
    bridge_fallback = os.path.join(
        get_package_share_directory("tb3_om_gz_sim"),
        "config",
        "bridge.yaml",
    )
    bridge_config = bridge_config_file(context, bridge_fallback)
    sim_args = {**config_args, "bridge_config": bridge_config}
    nav_args = {**config_args, "params_file": nav_params}

    return [
        include("tb3_om_gz_sim", "launch/sim.launch.py", sim_args),
        Node(
            package="tb3_om_cmd_mux",
            executable="cmd_mux",
            name="tb3_om_cmd_mux",
            parameters=control_params,
            output="screen",
        ),
        Node(
            package="tb3_om_mission_manager",
            executable="mission_manager",
            name="tb3_om_mission_manager",
            parameters=control_params,
            output="screen",
        ),
        include("tb3_om_navigation", "launch/navigation.launch.py", nav_args),
    ]


def include(pkg, relpath, launch_arguments=None):
    return IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory(pkg), relpath)
        ),
        launch_arguments=(launch_arguments or {}).items(),
    )


def generate_launch_description():
    return LaunchDescription([
        *declare_config_launch_arguments(),
        OpaqueFunction(function=launch_setup),
    ])
