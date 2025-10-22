# RealSense D455 Gazebo Description Package

## Overview

This ROS2 Jazzy package provides comprehensive URDF/Xacro description files and Gazebo simulation support for the Intel RealSense D455 depth camera. It is specifically designed for integration with the Open Manipulator-X robot and other robotic platforms.

## Features

- **Complete D455 URDF Model**: Accurate physical dimensions and visual meshes
- **Gazebo Simulation**: Full sensor simulation including:
  - RGB camera (1920x1080 @ 30fps)
  - Depth camera (1280x720 @ 30fps)
  - Infrared cameras (stereo pair)
  - IMU (accelerometer + gyroscope)
- **Open Manipulator Integration**: Pre-configured examples for mounting on OM-X
- **Configurable Parameters**: Adjustable resolution, frame rates, and sensor properties
- **Point Cloud Support**: Optional point cloud generation with depth alignment

## Package Structure

```
realsense_d455_gazebo_description/
├── config/           # Camera calibration and configuration files
├── examples/         # Example URDF files showing integration patterns
├── launch/           # Launch files for visualization and simulation
├── meshes/           # 3D mesh files for visual representation
├── rviz/             # RViz configuration files
├── urdf/             # URDF/Xacro macro definitions
└── worlds/           # Gazebo world files for testing
```

## Usage

### 1. Standalone Camera Visualization

View the D455 camera model in RViz:

```bash
ros2 launch realsense_d455_gazebo_description view_d455.launch.py
```

### 2. Gazebo Simulation

Launch the camera in Gazebo with sensor simulation:

```bash
ros2 launch realsense_d455_gazebo_description d455_gazebo.launch.py
```

### 3. Integration with Open Manipulator-X

Include the camera in your robot description:

```xml
<xacro:include filename="$(find realsense_d455_gazebo_description)/urdf/d455_macro.urdf.xacro"/>

<xacro:realsense_d455 
  parent="link5" 
  name="camera"
  use_nominal_extrinsics="true">
  <origin xyz="0.05 0 0.02" rpy="0 0 0"/>
</xacro:realsense_d455>
```

See `examples/` for complete integration examples.

## URDF Macro Parameters

### Required Parameters

- `parent`: Parent link to attach the camera to
- `name`: Prefix for camera frames and topics (default: "camera")

### Optional Parameters

#### Camera Configuration
- `use_nominal_extrinsics`: Use factory calibration (default: false)
- `topics_ns`: ROS topic namespace (default: "camera")
- `visualize`: Show sensor frustum in Gazebo (default: false)

#### Depth Camera
- `depth_width`: Depth image width (default: 1280)
- `depth_height`: Depth image height (default: 720)
- `depth_fps`: Depth frame rate (default: 30)
- `clip_distance`: Max depth in meters (default: -1.0, unlimited)
- `align_depth`: Align depth to color frame (default: false)

#### Color Camera
- `color_width`: RGB image width (default: 1920)
- `color_height`: RGB image height (default: 1080)
- `color_fps`: RGB frame rate (default: 30)

#### Infrared Cameras
- `infra_width`: IR image width (default: 1280)
- `infra_height`: IR image height (default: 720)
- `infra_fps`: IR frame rate (default: 30)

#### IMU
- `unite_imu_method`: Combine accel/gyro topics (default: false)
- `accel_fps`: Accelerometer rate (default: 250)
- `gyro_fps`: Gyroscope rate (default: 400)

#### Point Cloud
- `enable_pointCloud`: Generate point cloud data (default: false)

## Published Topics (in simulation)

When `name="camera"`:

- `/camera/color/image_raw`: RGB image
- `/camera/color/camera_info`: RGB camera info
- `/camera/depth/image_raw`: Depth image
- `/camera/depth/camera_info`: Depth camera info
- `/camera/infra1/image_raw`: Left IR image
- `/camera/infra2/image_raw`: Right IR image
- `/camera/imu`: IMU data (accelerometer + gyroscope)
- `/camera/points` (optional): Point cloud

## TF Frames

The following TF frames are created (with default `name="camera"`):

- `camera_link`: Main camera body
- `camera_depth_frame`: Depth camera reference
- `camera_depth_optical_frame`: Depth optical frame (OpenCV convention)
- `camera_color_frame`: RGB camera reference
- `camera_color_optical_frame`: RGB optical frame
- `camera_infra1_frame`: Left IR camera
- `camera_infra2_frame`: Right IR camera
- `camera_imu_frame`: IMU reference frame

## Dependencies

- ROS2 Jazzy
- Gazebo Harmonic (via ros_gz packages)
- xacro
- robot_state_publisher
- rviz2

## Integration with Open Manipulator-X

This package is designed to work seamlessly with the Open Manipulator-X robot. Common mounting locations:

1. **End Effector Mount** (`link5`): Forward-facing for manipulation tasks
2. **Wrist Mount** (`link4`): Angled view with better workspace coverage  
3. **Base Mount** (`link1`): Fixed external view for workspace monitoring

See `examples/omx_with_d455.urdf.xacro` for a complete example.

## Physical Specifications

Based on Intel RealSense D455 datasheet:

- Dimensions: 124mm x 29mm x 26mm
- Weight: 72g
- Depth Range: 0.6m - 6m (optimal)
- RGB FOV: 69.4° × 42.5°
- Depth FOV: 87° × 58°
- IMU: 6-axis (3-axis gyro + 3-axis accel)

## License

This package is licensed under Apache 2.0, consistent with Intel RealSense SDK and Open Manipulator packages.

## References

- [Intel RealSense D455 Product Page](https://www.intelrealsense.com/depth-camera-d455/)
- [RealSense ROS2 Wrapper](https://github.com/IntelRealSense/realsense-ros)
- [Open Manipulator Documentation](https://emanual.robotis.com/docs/en/platform/openmanipulator_x/)
- [Gazebo Harmonic Documentation](https://gazebosim.org/docs/harmonic)

## Contributing

Please report issues or submit improvements through your project's issue tracker.

## Author

Maintained by Tele for Open Manipulator-X integration.
Original RealSense models © Intel Corporation.
