import importlib.util
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import AppendEnvironmentVariable, DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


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
    desc_share = get_package_share_directory("tb3_om_description")
    sim_share = get_package_share_directory("tb3_om_gz_sim")
    ros_gz_sim_share = get_package_share_directory("ros_gz_sim")

    world = os.path.join(sim_share, "worlds", "tb3_om_world.sdf")
    bridge_fallback = os.path.join(sim_share, "config", "bridge.yaml")
    bridge_config = LaunchConfiguration("bridge_config").perform(context)
    if not bridge_config:
        bridge_config = resolver.bridge_config_file(context, bridge_fallback)

    return [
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
    ]


def generate_launch_description():
    resolver = load_config_resolver()
    return LaunchDescription([
        *resolver.declare_config_launch_arguments(),
        DeclareLaunchArgument(
            "bridge_config",
            default_value="",
            description="Resolved ros_gz_bridge config file from bringup; resolved from robot_config when empty.",
        ),
        OpaqueFunction(function=launch_setup),
    ])
