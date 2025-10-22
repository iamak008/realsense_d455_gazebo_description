# Quick Reference: RealSense D455 with Open Manipulator-X

## Build & Source
```bash
cd ~/robotics/omx_vnc_ws
colcon build --packages-select realsense_d455_gazebo_description
source install/setup.bash
```

## Launch Commands

### View in RViz (No Simulation)
```bash
ros2 launch realsense_d455_gazebo_description view_d455.launch.py
```

### Standalone in Gazebo
```bash
ros2 launch realsense_d455_gazebo_description d455_gazebo.launch.py
```

### With Open Manipulator-X
```bash
ros2 launch realsense_d455_gazebo_description omx_with_d455_gazebo.launch.py
```

## Basic URDF Integration

```xml
<!-- Include camera macro -->
<xacro:include filename="$(find realsense_d455_gazebo_description)/urdf/d455_macro.urdf.xacro"/>

<!-- Attach to robot -->
<xacro:realsense_d455 
  parent="link5" 
  name="camera"
  use_gazebo="true"
  enable_pointCloud="true">
  <origin xyz="0.05 0 0.03" rpy="0 0 0"/>
</xacro:realsense_d455>
```

## Camera Topics

```bash
/camera/color/image_raw          # RGB image
/camera/depth/image_raw          # Depth image
/camera/infra1/image_raw         # Left IR
/camera/infra2/image_raw         # Right IR
/camera/imu                      # IMU data
/camera/points                   # Point cloud (if enabled)
```

## Common Mounting Positions

### Forward-facing on wrist
```xml
<origin xyz="0.05 0 0.03" rpy="0 0 0"/>
```

### Downward-facing (90°)
```xml
<origin xyz="0.04 0 0.01" rpy="0 1.5708 0"/>
```

### Angled (45°)
```xml
<origin xyz="0.05 0 0.02" rpy="0 0.7854 0"/>
```

## Verification Commands

```bash
# Check package
ros2 pkg prefix realsense_d455_gazebo_description

# Validate URDF
xacro $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/urdf/d455_standalone.urdf.xacro > /tmp/test.urdf
check_urdf /tmp/test.urdf

# Check topics (after launch)
ros2 topic list | grep camera
ros2 topic hz /camera/color/image_raw

# View TF tree
ros2 run tf2_tools view_frames
```

## Troubleshooting

### No camera topics?
- Verify `use_gazebo="true"` in URDF
- Check Gazebo bridge: `ros2 node list | grep bridge`

### Mesh not found?
```bash
ls $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/meshes/
```

### TF errors?
```bash
ros2 run tf2_tools view_frames
ros2 run tf2_ros tf2_monitor
```

## Performance Tuning

### Reduce resolution for better performance
```xml
depth_width="640" depth_height="480" depth_fps="15"
color_width="640" color_height="480" color_fps="15"
enable_pointCloud="false"
```

## Documentation Files

- `README.md` - Package overview and API
- `INTEGRATION_GUIDE.md` - Detailed integration steps
- `BUILD_AND_VERIFY.md` - All test commands
- `PACKAGE_SUMMARY.md` - Complete summary
- `examples/` - Working integration examples

## Key Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `parent` | (required) | Parent link name |
| `name` | camera | Camera prefix |
| `use_gazebo` | false | Enable simulation |
| `enable_pointCloud` | false | Generate point cloud |
| `depth_width` | 1280 | Depth resolution |
| `depth_height` | 720 | Depth resolution |
| `color_width` | 1920 | RGB resolution |
| `color_height` | 1080 | RGB resolution |

## Quick Test Sequence

```bash
# 1. Build
colcon build --packages-select realsense_d455_gazebo_description
source install/setup.bash

# 2. Verify
ros2 pkg prefix realsense_d455_gazebo_description

# 3. Test URDF
xacro $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/urdf/d455_standalone.urdf.xacro > /tmp/test.urdf
check_urdf /tmp/test.urdf

# 4. Launch (Ctrl+C when satisfied)
ros2 launch realsense_d455_gazebo_description view_d455.launch.py
```

---

**Package Location:** `/home/tele/robotics/omx_vnc_ws/src/realsense_d455_gazebo_description/`

**Ready to build!** See `BUILD_AND_VERIFY.md` for complete testing procedure.
