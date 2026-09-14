# rs_multi_camera_from_yaml_launch.py
import yaml
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo, OpaqueFunction, TimerAction
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
import launch_ros.actions

def launch_nodes_from_yaml(context, *args, **kwargs):
    # Get the path to the YAML file from the launch argument
    config_file_path = LaunchConfiguration('config_file').perform(context)

    # Load the YAML file
    with open(config_file_path, 'r') as f:
        config_data = yaml.safe_load(f)
        camera_start_delay = float(
            LaunchConfiguration('camera_start_delay_sec').perform(context)
        )

    # D435 devices share the USB controller. Starting both cameras at the
    # same time can make librealsense reconfigure streams concurrently and
    # has caused intermittent SIGSEGV on the second camera during boot.
    nodes_to_launch = []

    # Loop through each camera defined in the 'cameras' list in the YAML
    for camera_info in config_data.get('cameras', []):
        # Construct the parameter dictionary for this specific camera
        params = {
            'camera_name': camera_info['name'],
            'camera_namespace': camera_info.get('namespace', camera_info['name']),
            'serial_no': camera_info['serial_no'],
        }

        # Handle resolution parameters
        if 'resolution' in camera_info:
            res = camera_info['resolution']
            params['rgb_camera.color_profile'] = \
                f"{res['width']},{res['height']},{res['fps']}"

        # add depth resolution
        depth_res = camera_info.get('depth_resolution', camera_info.get('resolution'))
        if depth_res:
            params['depth_module.depth_profile'] = \
                f"{depth_res['width']},{depth_res['height']},{depth_res['fps']}"

        # Any other key is passed straight through as a node parameter.
        # NOTE on aarch64 librealsense builds the NEON pointcloud, named
        # "Pointcloud (NEON)", and realsense2_camera derives filter parameter
        # names from the filter's own name. Its parameters are therefore
        # pointcloud__neon_.* and NOT pointcloud.* -- a config using
        # pointcloud.enable is silently ignored: the parameter is never
        # declared, no /depth/color/points appears, and nothing is logged.
        # On x86 the same parameters are pointcloud.*.
        # See docker/realsense/HANDBOOK-ros2-multicam.md.
        for key, value in camera_info.items():
            if key not in ['name', 'namespace', 'serial_no',
                           'resolution', 'depth_resolution']:
                params[key] = value

        # Create the ROS Node for this camera
        camera_node = launch_ros.actions.Node(
            package='realsense2_camera',
            namespace=params['camera_namespace'],
            name=params['camera_name'],
            executable='realsense2_camera_node',
            parameters=[params],
            output='screen',
            emulate_tty=True,
        )
        if not nodes_to_launch:
            nodes_to_launch.append(camera_node)
        else:
            # Give the first camera time to finish opening depth and RGB
            # profiles before touching the next USB device.
            nodes_to_launch.append(
                TimerAction(
                    period=camera_start_delay,
                    actions=[
                        LogInfo(
                            msg=f"[RealSense] starting {camera_info['name']} after USB settling"
                        ),
                        camera_node,
                    ],
                )
            )

    return nodes_to_launch

def generate_launch_description():
    # Default camera config from service/config
    config_root = LaunchConfiguration('config_root')
    default_config_file = PathJoinSubstitution([config_root, 'camera', 'rs_camera.yaml'])

    return LaunchDescription([
        DeclareLaunchArgument(
            'config_root',
            default_value='/home/harvey/ros2_amr100/service/config/AMR100',
            description='External config root path'
        ),
        DeclareLaunchArgument(
            'config_file',
            default_value=default_config_file,
            description='Path to the YAML file with multiple camera configurations.'
        ),
        DeclareLaunchArgument(
            'camera_start_delay_sec',
            default_value='20.0',
            description='Delay before starting each additional RealSense camera.'
        ),
        # OpaqueFunction calls our function to generate the nodes at launch time
        OpaqueFunction(function=launch_nodes_from_yaml)
    ])
