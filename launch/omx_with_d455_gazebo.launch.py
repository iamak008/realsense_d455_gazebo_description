#!/usr/bin/env python3
"""
Launch file for Open Manipulator-X with RealSense D455 camera in Gazebo.
This integrates the D455 camera with the OM-X robot for simulation.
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
            'prefix',
            default_value='',
            description='Prefix for robot links and joints'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'use_sim',
            default_value='true',
            description='Use simulation (Gazebo)'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'use_fake_hardware',
            default_value='false',
            description='Use fake hardware interface'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'camera_name',
            default_value='camera',
            description='Name/prefix for the camera'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'enable_pointCloud',
            default_value='true',
            description='Enable point cloud generation'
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
            'world',
            default_value='default.sdf',
            description='Gazebo world file'
        )
    )
    
    # Initialize arguments
    prefix = LaunchConfiguration('prefix')
    use_sim = LaunchConfiguration('use_sim')
    use_fake_hardware = LaunchConfiguration('use_fake_hardware')
    camera_name = LaunchConfiguration('camera_name')
    enable_pointCloud = LaunchConfiguration('enable_pointCloud')
    enable_rviz = LaunchConfiguration('enable_rviz')
    world = LaunchConfiguration('world')
    
    # Get URDF via xacro
    robot_description_content = Command([
        PathJoinSubstitution([FindExecutable(name='xacro')]),
        ' ',
        PathJoinSubstitution([
            FindPackageShare('realsense_d455_gazebo_description'),
            'examples',
            'omx_with_d455.urdf.xacro'
        ]),
        ' ',
        'prefix:=', prefix,
        ' ',
        'use_sim:=', use_sim,
        ' ',
        'use_fake_hardware:=', use_fake_hardware,
        ' ',
        'camera_name:=', camera_name,
        ' ',
        'enable_camera_gazebo:=true',
        ' ',
        'enable_pointCloud:=', enable_pointCloud,
    ])
    
    robot_description = {'robot_description': robot_description_content}
    
    # Robot state publisher
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='both',
        parameters=[
            robot_description,
            {'use_sim_time': True}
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
    
    # Spawn robot entity
    spawn_entity = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-topic', 'robot_description',
            '-name', 'open_manipulator_with_camera',
            '-allow_renaming', 'true',
        ],
        output='screen',
    )
    
    # RViz node (optional)
    rviz_config_file = PathJoinSubstitution([
        FindPackageShare('realsense_d455_gazebo_description'),
        'rviz',
        'omx_with_d455.rviz'
    ])
    
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='log',
        arguments=['-d', rviz_config_file],
        parameters=[{'use_sim_time': True}],
        condition=IfCondition(enable_rviz)
    )
    
    # Controller manager (for OM-X control)
    controller_manager_node = Node(
        package='controller_manager',
        executable='ros2_control_node',
        parameters=[
            robot_description,
            PathJoinSubstitution([
                FindPackageShare('open_manipulator_bringup'),
                'config',
                'open_manipulator_x',
                'hardware_controller_manager.yaml'
            ])
        ],
        output='screen',
    )
    
    # Load controllers
    load_joint_state_broadcaster = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster', '--controller-manager', '/controller_manager'],
        output='screen',
    )
    
    load_arm_controller = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['arm_controller', '--controller-manager', '/controller_manager'],
        output='screen',
    )
    
    # Bridge for camera topics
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
            'use_sim_time': True
        }],
        output='screen'
    )
    
    nodes = [
        robot_state_publisher_node,
        gazebo,
        spawn_entity,
        gz_bridge,
        rviz_node,
        # Note: Uncomment these if you want to load controllers automatically
        # controller_manager_node,
        # load_joint_state_broadcaster,
        # load_arm_controller,
    ]
    
    return LaunchDescription(declared_arguments + nodes)
