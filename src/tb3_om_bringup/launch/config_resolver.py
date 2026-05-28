import os
import tempfile

import yaml
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration


DEFAULT_CONFIG_ROOT = "/ros2_ws/robot_config"
DEFAULT_PROFILE = "sim_lab_turtlebot_sim"
DEFAULT_MODE = "sim"
DEFAULT_ROBOT = "turtlebot_sim"
DEFAULT_ENV = "lab"
DEFAULT_USE_SIM_TIME = "true"


def declare_config_launch_arguments():
    return [
        DeclareLaunchArgument(
            "config_root",
            default_value=DEFAULT_CONFIG_ROOT,
            description="External runtime config root next to src/.",
        ),
        DeclareLaunchArgument(
            "profile",
            default_value=DEFAULT_PROFILE,
            description="Profile override file under profiles/<profile>.yaml.",
        ),
        DeclareLaunchArgument(
            "mode",
            default_value=DEFAULT_MODE,
            description="Mode selector under modes/<mode>/.",
        ),
        DeclareLaunchArgument(
            "robot",
            default_value=DEFAULT_ROBOT,
            description="Robot selector under robots/<robot>/.",
        ),
        DeclareLaunchArgument(
            "env",
            default_value=DEFAULT_ENV,
            description="Environment selector under envs/<env>/.",
        ),
        DeclareLaunchArgument(
            "use_sim_time",
            default_value=DEFAULT_USE_SIM_TIME,
            description="Use simulation time for launched components.",
        ),
    ]


def config_launch_arguments(context):
    return {
        "config_root": LaunchConfiguration("config_root").perform(context),
        "profile": LaunchConfiguration("profile").perform(context),
        "mode": LaunchConfiguration("mode").perform(context),
        "robot": LaunchConfiguration("robot").perform(context),
        "env": LaunchConfiguration("env").perform(context),
        "use_sim_time": LaunchConfiguration("use_sim_time").perform(context),
    }


def config_launch_argument_items(context):
    return config_launch_arguments(context).items()


def layered_param_files(context, domain_name, fallback=None, explicit_overrides=None):
    layers = []
    if fallback and os.path.exists(fallback):
        layers.append(fallback)
    layers.extend(existing_domain_paths(context, domain_name))
    if explicit_overrides:
        layers.append(explicit_overrides)
    return layers


def existing_domain_paths(context, domain_name):
    args = config_launch_arguments(context)
    root = args["config_root"]
    candidates = [
        os.path.join(root, "common", domain_name),
        os.path.join(root, "modes", args["mode"], domain_name),
        os.path.join(root, "robots", args["robot"], domain_name),
        os.path.join(root, "envs", args["env"], domain_name),
        os.path.join(root, "profiles", f"{args['profile']}.yaml"),
    ]
    return [path for path in candidates if os.path.exists(path)]


def validate_config_root(context):
    args = config_launch_arguments(context)
    root = args["config_root"]
    if os.path.exists(root) and not os.path.isdir(root):
        raise RuntimeError(f"config_root is not a directory: {root}")


def merged_param_file(context, domain_name, fallback, output_name, explicit_overrides=None):
    layers = layered_param_files(context, domain_name, fallback, explicit_overrides)
    if len(layers) <= 1:
        return layers[0] if layers else fallback

    merged = {}
    for path in layers:
        with open(path, "r", encoding="utf-8") as stream:
            data = yaml.safe_load(stream) or {}
        if isinstance(data, dict):
            merged = _deep_merge(merged, data)

    out_dir = os.path.join(tempfile.gettempdir(), "tb3_om_runtime")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, output_name)
    with open(out_path, "w", encoding="utf-8") as stream:
        yaml.safe_dump(merged, stream, sort_keys=False)
    return out_path


def bridge_config_file(context, fallback):
    candidates = layered_param_files(context, "gz_bridge.yaml", fallback)
    for path in reversed(candidates):
        if _is_yaml_list(path):
            return path
    return fallback


def _is_yaml_list(path):
    try:
        with open(path, "r", encoding="utf-8") as stream:
            return isinstance(yaml.safe_load(stream), list)
    except OSError:
        return False


def _deep_merge(base, override):
    result = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value
    return result
