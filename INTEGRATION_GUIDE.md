# Integration Guide: RealSense D455 with Open Manipulator-X

This guide explains how to integrate the RealSense D455 camera with your Open Manipulator-X robot using the `realsense_d455_gazebo_description` package.

## Table of Contents

1. [Quick Start](#quick-start)
2. [Package Integration](#package-integration)
3. [Camera Mounting Options](#camera-mounting-options)
4. [Launch Files](#launch-files)
5. [Configuration](#configuration)
6. [Troubleshooting](#troubleshooting)

## Quick Start

### 1. Build the Package

```bash
cd ~/robotics/omx_vnc_ws
colcon build --packages-select realsense_d455_gazebo_description
source install/setup.bash
```

### 2. Test Standalone Camera

View the camera model in RViz:
```bash
ros2 launch realsense_d455_gazebo_description view_d455.launch.py
```

### 3. Test in Gazebo Simulation

Launch camera with sensor simulation:
```bash
ros2 launch realsense_d455_gazebo_description d455_gazebo.launch.py
```

### 4. Launch with Open Manipulator-X

Full robot + camera simulation:
```bash
ros2 launch realsense_d455_gazebo_description omx_with_d455_gazebo.launch.py
```

## Package Integration

### Method 1: Using Example URDF (Recommended)

Copy and modify the example integration file:

```bash
cp ~/robotics/omx_vnc_ws/src/realsense_d455_gazebo_description/examples/omx_with_d455.urdf.xacro \
   ~/robotics/omx_vnc_ws/src/YOUR_PACKAGE/urdf/
```

Then customize the camera mount position in the `<origin>` tag.

### Method 2: Direct Integration into Existing URDF

Add these lines to your existing Open Manipulator-X URDF:

```xml
<!-- Include D455 camera macro -->
<xacro:include filename="$(find realsense_d455_gazebo_description)/urdf/d455_macro.urdf.xacro"/>

<!-- Attach camera to robot -->
<xacro:realsense_d455 
  parent="link5" 
  name="camera"
  use_nominal_extrinsics="true"
  use_gazebo="true"
  enable_pointCloud="true">
  <origin xyz="0.05 0 0.03" rpy="0 0 0"/>
</xacro:realsense_d455>
```

### Method 3: Using Mounting Macros

For pre-configured mounting options:

```xml
<xacro:include filename="$(find realsense_d455_gazebo_description)/examples/omx_d455_mounting_options.urdf.xacro"/>

<!-- Forward-facing wrist mount -->
<xacro:d455_wrist_forward parent="link5" camera_name="camera"/>

<!-- OR downward-facing wrist mount -->
<xacro:d455_wrist_down parent="link5" camera_name="camera"/>

<!-- OR 45-degree angled mount -->
<xacro:d455_wrist_angled parent="link5" camera_name="camera"/>
```

## Camera Mounting Options

### Recommended Mounting Positions

#### 1. Wrist Mount (link5) - Forward Facing
**Best for:** Object manipulation, grasping tasks

```xml
<origin xyz="0.05 0 0.03" rpy="0 0 0"/>
```

**Advantages:**
- Camera moves with end effector
- Direct view of target objects
- Ideal for pick-and-place operations

**Considerations:**
- Additional payload on wrist (~72g)
- May affect workspace reach slightly

#### 2. Wrist Mount (link5) - Downward Facing
**Best for:** Table inspection, workspace monitoring

```xml
<origin xyz="0.04 0 0.01" rpy="0 1.5708 0"/>
```

**Advantages:**
- Top-down view of workspace
- Good for 2D object detection
- Consistent perspective during manipulation

**Considerations:**
- Limited forward view
- Requires robot to be above target

#### 3. Wrist Mount (link5) - Angled (45°)
**Best for:** Versatile applications, combined forward/down view

```xml
<origin xyz="0.05 0 0.02" rpy="0 0.7854 0"/>
```

**Advantages:**
- Compromise between forward and downward views
- Good for general-purpose tasks
- More flexible positioning

#### 4. Base External Mount (link1)
**Best for:** Fixed workspace observation, external monitoring

```xml
<origin xyz="0.3 0.2 0.4" rpy="0 0.3 -0.7854"/>
```

**Advantages:**
- No impact on robot payload
- Stable viewpoint
- Can monitor entire workspace

**Considerations:**
- Static viewpoint
- Requires external mounting structure
- May have occlusion issues

### Physical Considerations

- **Camera Weight:** 72g
- **Camera Dimensions:** 124mm × 29mm × 26mm
- **Moment of Inertia:** Consider impact on joint torques
- **Cable Management:** Plan for USB cable routing
- **Workspace:** Verify no collisions with environment

## Launch Files

### view_d455.launch.py

Visualize camera model in RViz (no simulation).

**Usage:**
```bash
ros2 launch realsense_d455_gazebo_description view_d455.launch.py camera_name:=my_camera
```

**Parameters:**
- `camera_name` (default: "camera"): Camera frame prefix

### d455_gazebo.launch.py

Standalone camera in Gazebo with sensor simulation.

**Usage:**
```bash
ros2 launch realsense_d455_gazebo_description d455_gazebo.launch.py \
  camera_name:=camera \
  enable_rviz:=true \
  enable_pointCloud:=true
```

**Parameters:**
- `camera_name` (default: "camera"): Camera frame prefix
- `world` (default: "default.sdf"): Gazebo world file
- `use_sim_time` (default: "true"): Use simulation time
- `enable_rviz` (default: "true"): Launch RViz
- `enable_pointCloud` (default: "true"): Generate point clouds

### omx_with_d455_gazebo.launch.py

Full OM-X robot with D455 camera in Gazebo.

**Usage:**
```bash
ros2 launch realsense_d455_gazebo_description omx_with_d455_gazebo.launch.py \
  camera_name:=camera \
  enable_pointCloud:=true \
  enable_rviz:=true
```

**Parameters:**
- `prefix` (default: ""): Robot link/joint prefix
- `use_sim` (default: "true"): Use simulation mode
- `camera_name` (default: "camera"): Camera frame prefix
- `enable_pointCloud` (default: "true"): Generate point clouds
- `enable_rviz` (default: "true"): Launch RViz
- `world` (default: "default.sdf"): Gazebo world file

## Configuration

### Camera Parameters

Edit `config/d455_params.yaml` to customize camera settings:

```yaml
camera:
  ros__parameters:
    # Image resolution
    color:
      width: 1920
      height: 1080
      fps: 30
    
    depth:
      width: 1280
      height: 720
      fps: 30
    
    # Enable/disable streams
    enable_color: true
    enable_depth: true
    enable_pointcloud: true
    
    # Processing
    align_depth: false
    clip_distance: -1.0
```

### Gazebo Bridge Topics

Edit `config/gz_bridge.yaml` to add/modify topic mappings:

```yaml
- ros_topic_name: /camera/color/image_raw
  gz_topic_name: /camera/color/image_raw
  ros_type_name: sensor_msgs/msg/Image
  gz_type_name: gz.msgs.Image
```

### URDF Macro Parameters

When including the camera in your URDF:

```xml
<xacro:realsense_d455 
  parent="link5"                      <!-- Required: parent link -->
  name="camera"                       <!-- Camera name prefix -->
  use_nominal_extrinsics="true"       <!-- Use factory calibration -->
  use_gazebo="true"                   <!-- Enable Gazebo sensors -->
  topics_ns="camera"                  <!-- ROS topic namespace -->
  visualize="false"                   <!-- Show sensor frustum -->
  enable_pointCloud="true"            <!-- Generate point cloud -->
  align_depth="false"                 <!-- Align depth to color -->
  depth_width="1280"                  <!-- Depth resolution -->
  depth_height="720"
  depth_fps="30"
  color_width="1920"                  <!-- Color resolution -->
  color_height="1080"
  color_fps="30">
  <origin xyz="0.05 0 0.03" rpy="0 0 0"/>  <!-- Mount position -->
</xacro:realsense_d455>
```

## Published Topics

When `camera_name="camera"`:

### Image Topics
- `/camera/color/image_raw` - RGB image (sensor_msgs/Image)
- `/camera/color/camera_info` - RGB camera info
- `/camera/depth/image_raw` - Depth image (sensor_msgs/Image)
- `/camera/depth/camera_info` - Depth camera info
- `/camera/infra1/image_raw` - Left IR image
- `/camera/infra2/image_raw` - Right IR image

### Sensor Topics
- `/camera/imu` - IMU data (sensor_msgs/Imu)
- `/camera/points` - Point cloud (sensor_msgs/PointCloud2) [if enabled]

### TF Frames
- `camera_link` - Main camera body
- `camera_depth_optical_frame` - Depth optical frame
- `camera_color_optical_frame` - RGB optical frame
- `camera_infra1_optical_frame` - Left IR optical frame
- `camera_infra2_optical_frame` - Right IR optical frame
- `camera_imu_optical_frame` - IMU frame

## Troubleshooting

### Issue: Camera mesh not displaying

**Solution:** Ensure package is built and sourced:
```bash
colcon build --packages-select realsense_d455_gazebo_description
source install/setup.bash
```

### Issue: No camera topics in Gazebo

**Solution:** Check Gazebo bridge is running:
```bash
ros2 node list | grep bridge
ros2 topic list | grep camera
```

Verify `use_gazebo="true"` in your URDF.

### Issue: Point cloud not generated

**Solution:** Enable point cloud in URDF:
```xml
<xacro:realsense_d455 
  ...
  enable_pointCloud="true">
```

Or launch parameter:
```bash
ros2 launch ... enable_pointCloud:=true
```

### Issue: TF transform errors

**Solution:** Ensure robot_state_publisher is running:
```bash
ros2 node list | grep robot_state_publisher
ros2 run tf2_tools view_frames
```

### Issue: Camera collision with robot

**Solution:** Adjust mounting position in URDF:
- Move camera further from robot: increase `x` in origin
- Adjust height: modify `z` in origin
- Check collision geometry in `camera_link`

### Issue: Poor depth quality in simulation

**Limitations:** Gazebo depth simulation is approximate. For more realistic depth:
1. Use smaller `clip_distance` to reduce noise
2. Add Gaussian noise parameters in Gazebo sensor
3. Consider using real camera for critical applications

### Issue: High CPU usage

**Solution:** Reduce sensor resolution or frame rate:
```xml
depth_width="640"
depth_height="480"
depth_fps="15"
color_fps="15"
```

## Next Steps

1. **Calibration**: For physical camera, perform camera-to-robot calibration
2. **Vision Processing**: Integrate with computer vision packages (e.g., perception_pcl, opencv)
3. **MoveIt Integration**: Use camera data for collision avoidance
4. **Object Detection**: Connect to object detection pipelines
5. **Grasping**: Implement vision-guided grasping using depth data

## Additional Resources

- [RealSense D455 Datasheet](https://www.intelrealsense.com/depth-camera-d455/)
- [Open Manipulator Documentation](https://emanual.robotis.com/docs/en/platform/openmanipulator_x/)
- [ROS2 RealSense Wrapper](https://github.com/IntelRealSense/realsense-ros)
- [Gazebo Sensors](https://gazebosim.org/api/gazebo/6/sensors.html)

## Support

For issues specific to this integration package, check:
1. Package README.md
2. Example files in `examples/` directory
3. URDF files for parameter reference

For general RealSense or OM-X issues, refer to their respective documentation.
