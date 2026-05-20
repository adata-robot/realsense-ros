# rs_multi_camera_from_yaml_launch.py
import yaml
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
import launch_ros.actions

def launch_nodes_from_yaml(context, *args, **kwargs):
    # Get the path to the YAML file from the launch argument
    config_file_path = LaunchConfiguration('config_file').perform(context)

    # Load the YAML file
    with open(config_file_path, 'r') as f:
        config_data = yaml.safe_load(f)

    # This list will hold all the nodes we want to launch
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
            profile_str = f"{res['width']},{res['height']},{res['fps']}"
            params['depth_module.depth_profile'] = profile_str
            params['rgb_camera.color_profile'] = profile_str

        # Add any other parameters from the YAML to the dictionary
        # This allows you to set any parameter like 'pointcloud.enable' directly in the YAML
        for key, value in camera_info.items():
            if key not in ['name', 'namespace', 'serial_no', 'resolution']:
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
        nodes_to_launch.append(camera_node)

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
        # OpaqueFunction calls our function to generate the nodes at launch time
        OpaqueFunction(function=launch_nodes_from_yaml)
    ])
