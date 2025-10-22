# Build and Verification Guide

## Package: realsense_d455_gazebo_description

This document provides the commands to build, verify, and test the RealSense D455 Gazebo description package.

---

## 1. Package Build Commands

### Build the package
```bash
cd ~/robotics/omx_vnc_ws
colcon build --packages-select realsense_d455_gazebo_description
```

### Build with verbose output (for debugging)
```bash
colcon build --packages-select realsense_d455_gazebo_description --event-handlers console_direct+
```

### Clean build (if needed)
```bash
rm -rf build/realsense_d455_gazebo_description install/realsense_d455_gazebo_description
colcon build --packages-select realsense_d455_gazebo_description
```

### Source the workspace
```bash
source ~/robotics/omx_vnc_ws/install/setup.bash
```

---

## 2. Package Verification Commands

### Verify package installation
```bash
ros2 pkg list | grep realsense_d455_gazebo_description
```

### Check package contents
```bash
ros2 pkg prefix realsense_d455_gazebo_description
ls -R $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/
```

### List available launch files
```bash
ls $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/launch/
```

### Verify URDF files
```bash
ls $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/urdf/
```

### Check mesh files
```bash
ls $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/meshes/
```

---

## 3. URDF Validation Commands

### Validate standalone camera URDF
```bash
xacro $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/urdf/d455_standalone.urdf.xacro > /tmp/d455_test.urdf
check_urdf /tmp/d455_test.urdf
```

### Validate Gazebo-enabled camera URDF
```bash
xacro $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/urdf/d455_gazebo_standalone.urdf.xacro > /tmp/d455_gazebo_test.urdf
check_urdf /tmp/d455_gazebo_test.urdf
```

### Validate OM-X integration example
```bash
xacro $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/examples/omx_with_d455.urdf.xacro > /tmp/omx_d455_test.urdf
check_urdf /tmp/omx_d455_test.urdf
```

### View URDF as PDF (requires graphviz)
```bash
urdf_to_graphiz /tmp/d455_test.urdf
```

---

## 4. Visualization Tests

### Test 1: View camera model in RViz (no simulation)
```bash
ros2 launch realsense_d455_gazebo_description view_d455.launch.py
```

**Expected result:**
- RViz opens with camera model displayed
- TF frames visible for all camera components
- No errors in terminal

**Verify:**
```bash
# In another terminal
ros2 topic list | grep robot_description
ros2 run tf2_tools view_frames
# Check generated frames.pdf for complete TF tree
```

### Test 2: Standalone camera in Gazebo
```bash
ros2 launch realsense_d455_gazebo_description d455_gazebo.launch.py
```

**Expected result:**
- Gazebo opens with camera model
- RViz opens showing camera view
- Camera topics are published

**Verify:**
```bash
# In another terminal
ros2 topic list | grep camera
ros2 topic hz /camera/color/image_raw
ros2 topic hz /camera/depth/image_raw
ros2 topic echo /camera/imu --once
```

### Test 3: OM-X with D455 in Gazebo
```bash
ros2 launch realsense_d455_gazebo_description omx_with_d455_gazebo.launch.py
```

**Expected result:**
- Gazebo opens with OM-X robot and camera
- RViz shows robot model with camera
- Both robot and camera topics available

**Verify:**
```bash
# In another terminal
ros2 topic list | grep -E '(joint_states|camera)'
ros2 topic hz /joint_states
ros2 topic hz /camera/color/image_raw
```

---

## 5. Topic Verification

### List all camera topics
```bash
ros2 topic list | grep camera
```

**Expected topics:**
```
/camera/color/image_raw
/camera/color/camera_info
/camera/depth/image_raw
/camera/depth/camera_info
/camera/infra1/image_raw
/camera/infra1/camera_info
/camera/infra2/image_raw
/camera/infra2/camera_info
/camera/imu
/camera/points (if pointCloud enabled)
```

### Check topic data rates
```bash
ros2 topic hz /camera/color/image_raw
ros2 topic hz /camera/depth/image_raw
ros2 topic hz /camera/imu
```

**Expected rates:**
- color: ~30 Hz
- depth: ~30 Hz
- imu: ~400 Hz

### View image topics
```bash
ros2 run rqt_image_view rqt_image_view
```
Then select `/camera/color/image_raw` or `/camera/depth/image_raw`

### View point cloud (if enabled)
```bash
rviz2
# Add -> PointCloud2 -> Topic: /camera/points
```

---

## 6. TF Frame Verification

### View TF tree
```bash
ros2 run tf2_tools view_frames
evince frames.pdf
```

**Expected frames (with camera_name="camera"):**
```
world
└── camera_bottom_screw_frame
    └── camera_link
        ├── camera_depth_frame
        │   └── camera_depth_optical_frame
        ├── camera_color_frame
        │   └── camera_color_optical_frame
        ├── camera_infra1_frame
        │   └── camera_infra1_optical_frame
        ├── camera_infra2_frame
        │   └── camera_infra2_optical_frame
        ├── camera_accel_frame
        │   └── camera_accel_optical_frame
        ├── camera_gyro_frame
        │   └── camera_gyro_optical_frame
        └── camera_imu_frame
            └── camera_imu_optical_frame
```

### Check specific transform
```bash
ros2 run tf2_ros tf2_echo world camera_color_optical_frame
```

### List all TF frames
```bash
ros2 run tf2_ros tf2_monitor
```

---

## 7. Gazebo-ROS Bridge Verification

### Check bridge node
```bash
ros2 node list | grep bridge
```

### Check bridge topics
```bash
ros2 topic list | grep -E '(gz|camera)'
```

### Test bridge communication
```bash
# Terminal 1: Echo ROS topic
ros2 topic echo /camera/color/image_raw --once

# Terminal 2: Check Gazebo topic
gz topic -l | grep camera
gz topic -e -t /camera/color/image_raw
```

---

## 8. Integration Tests

### Test with custom camera name
```bash
ros2 launch realsense_d455_gazebo_description d455_gazebo.launch.py camera_name:=my_camera
# Verify topics use new name
ros2 topic list | grep my_camera
```

### Test without point cloud
```bash
ros2 launch realsense_d455_gazebo_description d455_gazebo.launch.py enable_pointCloud:=false
# Verify no /camera/points topic
ros2 topic list | grep points
```

### Test without RViz
```bash
ros2 launch realsense_d455_gazebo_description d455_gazebo.launch.py enable_rviz:=false
# Should only start Gazebo, not RViz
```

---

## 9. Performance Tests

### Check CPU usage
```bash
top
# Look for gz_sim and ros nodes
```

### Check memory usage
```bash
free -h
```

### Monitor message throughput
```bash
ros2 topic bw /camera/color/image_raw
ros2 topic bw /camera/depth/image_raw
ros2 topic bw /camera/points
```

**Expected bandwidth:**
- color (1920x1080 @ 30Hz): ~180 MB/s
- depth (1280x720 @ 30Hz): ~55 MB/s  
- points (if enabled): ~100-200 MB/s

---

## 10. Dependency Checks

### Check required ROS2 packages
```bash
ros2 pkg list | grep -E "(robot_state_publisher|xacro|rviz2|ros_gz)"
```

### Verify Gazebo installation
```bash
gz sim --version
gz topic -l
```

### Check for missing dependencies
```bash
rosdep check realsense_d455_gazebo_description
```

### Install missing dependencies
```bash
rosdep install --from-paths src/realsense_d455_gazebo_description --ignore-src -r -y
```

---

## 11. Troubleshooting Commands

### If mesh not found
```bash
# Check mesh file exists
ls $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/meshes/d455.stl

# Verify package path in URDF
grep "package://realsense_d455_gazebo_description" \
  $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/urdf/*.xacro
```

### If topics not publishing
```bash
# Check Gazebo sensors
gz topic -l | grep camera

# Check ROS bridge
ros2 node info /parameter_bridge

# Restart bridge manually
ros2 run ros_gz_bridge parameter_bridge /camera/color/image_raw@sensor_msgs/msg/Image@gz.msgs.Image
```

### If TF errors
```bash
# Check TF tree
ros2 run tf2_tools view_frames

# Check for broken transforms
ros2 run tf2_ros tf2_monitor

# Echo problematic transform
ros2 run tf2_ros tf2_echo <source_frame> <target_frame>
```

### Clear Gazebo cache
```bash
rm -rf ~/.gz/sim/
```

---

## 12. Expected Output Summary

After successful build and launch, you should have:

✅ **Package built and installed**
- CMake build completes without errors
- Package appears in `ros2 pkg list`

✅ **URDF validation passes**
- `check_urdf` reports no errors
- All required links and joints present

✅ **Visualization working**
- RViz displays camera model
- TF frames properly connected
- No missing mesh warnings

✅ **Gazebo simulation functional**
- Camera model loads in Gazebo
- Sensor plugins active
- Topics publishing at expected rates

✅ **ROS topics active**
- All camera topics present
- Data flowing at correct rates
- No transform errors

✅ **Integration successful**
- Camera attaches to OM-X correctly
- No collision issues
- Combined system operates smoothly

---

## 13. Documentation Check

Verify documentation files exist:
```bash
ls $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/*.md
```

Expected files:
- README.md
- INTEGRATION_GUIDE.md
- BUILD_AND_VERIFY.md (this file)

---

## Notes

- Always source the workspace before running commands
- Some tests require Gazebo and RViz to be installed
- Performance may vary based on system specifications
- For CI/CD integration, use headless Gazebo: `gz sim -s`

---

## Quick Test Sequence

Complete verification in one go:

```bash
# 1. Build
cd ~/robotics/omx_vnc_ws
colcon build --packages-select realsense_d455_gazebo_description
source install/setup.bash

# 2. Verify installation
ros2 pkg prefix realsense_d455_gazebo_description

# 3. Validate URDF
xacro $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/urdf/d455_standalone.urdf.xacro > /tmp/test.urdf && check_urdf /tmp/test.urdf

# 4. Quick visualization test (Ctrl+C after verifying it works)
timeout 10 ros2 launch realsense_d455_gazebo_description view_d455.launch.py

# 5. Check TF tree
ros2 run tf2_tools view_frames && evince frames.pdf

echo "All basic tests completed!"
```

---

End of Build and Verification Guide
