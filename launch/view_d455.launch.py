#!/usr/bin/env python3
"""
Launch file to visualize the RealSense D455 camera model in RViz.
This is useful for checking the camera model and frame structure.
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, FindExecutable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    # Declare arguments
    declared_arguments = []
    declared_arguments.append(
        DeclareLaunchArgument(
            'camera_name',
            default_value='camera',
            description='Name/prefix for the camera'
        )
    )
    
    # Initialize arguments
    camera_name = LaunchConfiguration('camera_name')
    
    # Get URDF via xacro
    robot_description_content = Command([
        PathJoinSubstitution([FindExecutable(name='xacro')]),
        ' ',
        PathJoinSubstitution([
            FindPackageShare('realsense_d455_gazebo_description'),
            'urdf',
            'd455_standalone.urdf.xacro'
        ]),
        ' ',
        'camera_name:=', camera_name,
    ])
    
    robot_description = {'robot_description': robot_description_content}
    
    # Robot state publisher node
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='both',
        parameters=[robot_description],
    )
    
    # Joint state publisher GUI (for interactive testing)
    joint_state_publisher_gui_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        output='screen',
    )
    
    # RViz node
    rviz_config_file = PathJoinSubstitution([
        FindPackageShare('realsense_d455_gazebo_description'),
        'rviz',
        'd455_view.rviz'
    ])
    
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='log',
        arguments=['-d', rviz_config_file],
    )
    
    nodes = [
        robot_state_publisher_node,
        joint_state_publisher_gui_node,
        rviz_node,
    ]
    
    return LaunchDescription(declared_arguments + nodes)
