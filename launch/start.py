from pathlib import Path

from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    pkg_dir = Path(get_package_share_directory('rslidar_sdk')).resolve()
    source_pkg_dir = Path(__file__).resolve().parents[1]
    config_file = str(source_pkg_dir / 'config' / 'config.yaml')
    rviz_config = str(pkg_dir / 'rviz' / 'rviz2.rviz')

    return LaunchDescription([
        Node(
            namespace='rslidar_sdk',
            package='rslidar_sdk',
            executable='rslidar_sdk_node',
            output='screen',
            parameters=[{'config_path': config_file}],
        ),
        Node(
            namespace='rviz2',
            package='rviz2',
            executable='rviz2',
            arguments=['-d', rviz_config],
        ),
    ])
