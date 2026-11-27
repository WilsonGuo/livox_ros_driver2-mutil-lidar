import os

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    current_dir = os.path.dirname(os.path.realpath(__file__))
    config_dir = os.path.join(current_dir, "..", "config")
    lidar_config = os.path.join(config_dir, "mixed_MID360_MID360s_config.json")
    frame_config = os.path.join(config_dir, "mixed_MID360_MID360s_frames.yaml")

    driver_parameters = [
        {"xfer_format": 0},          # PointCloud2（PointXYZRTL）
        {"multi_topic": 1},         # 每台雷达使用独立 Topic
        {"data_src": 0},            # 使用实时雷达数据
        {"publish_freq": 10.0},
        {"output_data_type": 0},
        {"frame_id": "livox_frame"},
        {"lvx_file_path": "/home/livox/livox_test.lvx"},
        {"user_config_path": lidar_config},
        {"cmdline_input_bd_code": "livox0000000001"},
        frame_config,
    ]

    return LaunchDescription(
        [
            Node(
                package="livox_ros_driver2",
                executable="livox_ros_driver2_node",
                name="livox_lidar_publisher",
                output="screen",
                parameters=driver_parameters,
            )
        ]
    )
