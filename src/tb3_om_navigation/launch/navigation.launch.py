import importlib.util
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, GroupAction, IncludeLaunchDescription, OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import SetRemap


def load_config_resolver():
    path = os.path.join(
        get_package_share_directory("tb3_om_bringup"),
        "launch",
        "config_resolver.py",
    )
    spec = importlib.util.spec_from_file_location("tb3_om_config_resolver", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def launch_setup(context, *_args, **_kwargs):
    resolver = load_config_resolver()
    resolver.validate_config_root(context)
    nav_share = get_package_share_directory("tb3_om_navigation")
    nav2_share = get_package_share_directory("nav2_bringup")
    fallback = os.path.join(nav_share, "config", "nav2_params.yaml")
    params = LaunchConfiguration("params_file").perform(context)
    if not params:
        params = resolver.merged_param_file(
            context,
            "navigation.yaml",
            fallback,
            "navigation_merged.yaml",
        )
    use_sim_time = LaunchConfiguration("use_sim_time").perform(context)

    return [
        GroupAction([
            SetRemap(src="/cmd_vel", dst="/nav2/cmd_vel"),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(nav2_share, "launch", "navigation_launch.py")
                ),
                launch_arguments={
                    "use_sim_time": use_sim_time,
                    "params_file": params,
                }.items(),
            ),
        ])
    ]


def generate_launch_description():
    resolver = load_config_resolver()
    return LaunchDescription([
        *resolver.declare_config_launch_arguments(),
        DeclareLaunchArgument(
            "params_file",
            default_value="",
            description="Resolved Nav2 params file from bringup; generated from robot_config when empty.",
        ),
        OpaqueFunction(function=launch_setup),
    ])
