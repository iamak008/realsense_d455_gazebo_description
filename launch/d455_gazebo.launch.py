#!/usr/bin/env python3
"""
Launch file to simulate the RealSense D455 camera in Gazebo.
This launches the camera with full sensor simulation.
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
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
    declared_arguments.append(
        DeclareLaunchArgument(
            'world',
            default_value='default.sdf',
            description='Gazebo world file'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='true',
            description='Use simulation time'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'enable_rviz',
            default_value='true',
            description='Launch RViz'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'enable_pointCloud',
            default_value='true',
            description='Enable point cloud generation'
        )
    )
    
    # Initialize arguments
    camera_name = LaunchConfiguration('camera_name')
    world = LaunchConfiguration('world')
    use_sim_time = LaunchConfiguration('use_sim_time')
    enable_rviz = LaunchConfiguration('enable_rviz')
    enable_pointCloud = LaunchConfiguration('enable_pointCloud')
    
    # Get URDF via xacro
    robot_description_content = Command([
        PathJoinSubstitution([FindExecutable(name='xacro')]),
        ' ',
        PathJoinSubstitution([
            FindPackageShare('realsense_d455_gazebo_description'),
            'urdf',
            'd455_gazebo_standalone.urdf.xacro'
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
        parameters=[
            robot_description,
            {'use_sim_time': use_sim_time}
        ],
    )
    
    # Gazebo launch
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            PathJoinSubstitution([
                FindPackageShare('ros_gz_sim'),
                'launch',
                'gz_sim.launch.py'
            ])
        ]),
        launch_arguments={
            'gz_args': PathJoinSubstitution([
                FindPackageShare('realsense_d455_gazebo_description'),
                'worlds',
                world
            ])
        }.items()
    )
    
    # Spawn entity
    spawn_entity = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-topic', 'robot_description',
            '-name', 'realsense_d455',
            '-allow_renaming', 'true',
        ],
        output='screen',
    )
    
    # RViz node (optional)
    rviz_config_file = PathJoinSubstitution([
        FindPackageShare('realsense_d455_gazebo_description'),
        'rviz',
        'd455_gazebo.rviz'
    ])
    
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='log',
        arguments=['-d', rviz_config_file],
        parameters=[{'use_sim_time': use_sim_time}],
        condition=IfCondition(enable_rviz)
    )
    
    # Bridge for camera topics (Gazebo to ROS2)
    bridge_params = PathJoinSubstitution([
        FindPackageShare('realsense_d455_gazebo_description'),
        'config',
        'gz_bridge.yaml'
    ])
    
    gz_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        parameters=[{
            'config_file': bridge_params,
            'use_sim_time': use_sim_time
        }],
        output='screen'
    )
    
    nodes = [
        robot_state_publisher_node,
        gazebo,
        spawn_entity,
        gz_bridge,
        rviz_node,
    ]
    
    return LaunchDescription(declared_arguments + nodes)
