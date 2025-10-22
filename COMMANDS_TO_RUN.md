# Commands to Run - RealSense D455 Gazebo Description Package

## ✅ Package Creation Complete!

The `realsense_d455_gazebo_description` package has been successfully created with all necessary files for integrating the RealSense D455 camera with Open Manipulator-X in ROS2 Jazzy and Gazebo Harmonic.

---

## 📋 Step-by-Step Build and Verification

### Step 1: Navigate to Workspace
```bash
cd ~/robotics/omx_vnc_ws
```

### Step 2: Build the Package
```bash
colcon build --packages-select realsense_d455_gazebo_description
```

**Expected Output:**
- Should complete without errors
- Look for: "Finished <<< realsense_d455_gazebo_description"

### Step 3: Source the Workspace
```bash
source install/setup.bash
```

### Step 4: Verify Package Installation
```bash
ros2 pkg prefix realsense_d455_gazebo_description
```

**Expected Output:**
```
/home/tele/robotics/omx_vnc_ws/install/realsense_d455_gazebo_description
```

---

## 🧪 Validation Tests (Run These)

### Test 1: Check Package Contents
```bash
ls -la $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/
```

**Expected:** Should show all directories (config, examples, launch, meshes, rviz, urdf, worlds)

### Test 2: Validate URDF Syntax
```bash
xacro $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/urdf/d455_standalone.urdf.xacro > /tmp/d455_test.urdf && check_urdf /tmp/d455_test.urdf
```

**Expected Output:**
```
robot name is: d455_standalone
---------- Successfully Parsed XML ---------------
```

### Test 3: Check URDF with OM-X Integration
```bash
xacro $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/examples/omx_with_d455.urdf.xacro > /tmp/omx_d455_test.urdf && check_urdf /tmp/omx_d455_test.urdf
```

**Expected Output:**
```
robot name is: omx_with_d455
---------- Successfully Parsed XML ---------------
```

### Test 4: List Launch Files
```bash
ls $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/launch/
```

**Expected Output:**
```
d455_gazebo.launch.py
omx_with_d455_gazebo.launch.py
view_d455.launch.py
```

### Test 5: Verify Mesh File
```bash
ls -lh $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/meshes/d455.stl
```

**Expected:** Should show the d455.stl file with a reasonable size

---

## 🎨 Visual Tests (Optional - Run if You Want to See It)

### Option A: View Camera Model in RViz (Simple Visualization)
```bash
ros2 launch realsense_d455_gazebo_description view_d455.launch.py
```

**What You'll See:**
- RViz window opens
- D455 camera model displayed
- TF frames visible
- Can rotate view with mouse

**To Exit:** Press Ctrl+C in terminal

### Option B: Standalone Camera in Gazebo (With Sensor Simulation)
```bash
ros2 launch realsense_d455_gazebo_description d455_gazebo.launch.py
```

**What You'll See:**
- Gazebo window with camera model
- RViz showing camera output
- Test objects in the scene
- Camera topics publishing

**To Exit:** Press Ctrl+C in terminal

### Option C: Full OM-X + Camera Integration (Complete System)
```bash
ros2 launch realsense_d455_gazebo_description omx_with_d455_gazebo.launch.py
```

**What You'll See:**
- Open Manipulator-X robot with camera attached
- Full simulation environment
- Both robot and camera functional
- All topics publishing

**To Exit:** Press Ctrl+C in terminal

---

## 🔍 Post-Launch Verification Commands

### While a Launch File is Running (Open New Terminal):

#### Check Published Topics
```bash
ros2 topic list | grep camera
```

**Expected Topics:**
```
/camera/color/image_raw
/camera/color/camera_info
/camera/depth/image_raw
/camera/depth/camera_info
/camera/infra1/image_raw
/camera/infra2/image_raw
/camera/imu
```

#### Check Topic Rates
```bash
ros2 topic hz /camera/color/image_raw
```

**Expected:** ~30 Hz

#### View TF Tree
```bash
ros2 run tf2_tools view_frames
```
Then open the generated `frames.pdf`:
```bash
evince frames.pdf
```

#### Echo Camera Data (Test One Frame)
```bash
ros2 topic echo /camera/color/image_raw --once
```

---

## 📊 Diagnostic Commands

### Check for Errors
```bash
ros2 topic echo /rosout
```

### List All Nodes
```bash
ros2 node list
```

### Check Node Info
```bash
ros2 node info /robot_state_publisher
```

### Monitor System Resources
```bash
top
# Look for gz_sim, rviz2, robot_state_publisher
```

---

## ✨ Success Indicators

You'll know everything is working correctly when:

✅ **Build Success:**
- `colcon build` completes without errors
- Package appears in `ros2 pkg list`

✅ **URDF Validation:**
- `check_urdf` reports "Successfully Parsed XML"
- No warnings about missing links or joints

✅ **Launch Success:**
- RViz/Gazebo windows open without errors
- Camera model is visible
- No red error messages in terminal

✅ **Topics Publishing:**
- `ros2 topic list` shows all camera topics
- `ros2 topic hz` shows ~30 Hz for images
- `ros2 topic echo` returns valid data

✅ **TF Tree Complete:**
- `view_frames` shows all camera frames
- No broken transforms
- Proper hierarchy: world → camera_link → optical_frames

---

## 🚨 If Something Goes Wrong

### Build Errors?
```bash
# Clean and rebuild
rm -rf build/realsense_d455_gazebo_description install/realsense_d455_gazebo_description
colcon build --packages-select realsense_d455_gazebo_description --event-handlers console_direct+
```

### Missing Dependencies?
```bash
rosdep install --from-paths src/realsense_d455_gazebo_description --ignore-src -r -y
```

### Mesh Not Found?
```bash
# Verify mesh exists
ls $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/meshes/d455.stl
```

### No Topics?
- Ensure you sourced: `source install/setup.bash`
- Check Gazebo is running: `gz topic -l`
- Verify bridge: `ros2 node list | grep bridge`

---

## 📚 Documentation to Reference

After successful build, read these files for more details:

1. **QUICK_REFERENCE.md** - Quick command reference
2. **INTEGRATION_GUIDE.md** - Detailed integration instructions
3. **BUILD_AND_VERIFY.md** - Comprehensive testing guide
4. **README.md** - Full package documentation
5. **PACKAGE_SUMMARY.md** - Complete package overview

All located in:
```bash
/home/tele/robotics/omx_vnc_ws/src/realsense_d455_gazebo_description/
```

---

## 🎯 Recommended Testing Sequence

```bash
# 1. Basic build and verification (REQUIRED)
cd ~/robotics/omx_vnc_ws
colcon build --packages-select realsense_d455_gazebo_description
source install/setup.bash
ros2 pkg prefix realsense_d455_gazebo_description

# 2. URDF validation (REQUIRED)
xacro $(ros2 pkg prefix realsense_d455_gazebo_description)/share/realsense_d455_gazebo_description/urdf/d455_standalone.urdf.xacro > /tmp/test.urdf
check_urdf /tmp/test.urdf

# 3. Quick visual test (OPTIONAL - only if you want to see it work)
ros2 launch realsense_d455_gazebo_description view_d455.launch.py
# Press Ctrl+C after verifying it works

# 4. Integration test (OPTIONAL - only if you want to test with OM-X)
ros2 launch realsense_d455_gazebo_description omx_with_d455_gazebo.launch.py
# Press Ctrl+C after verifying it works
```

---

## 📝 What to Report Back

After running the commands, please provide:

1. **Build Output:**
   - Did `colcon build` succeed?
   - Any warnings or errors?

2. **URDF Validation:**
   - Did `check_urdf` pass?
   - Output message?

3. **Package Check:**
   - Output of `ros2 pkg prefix realsense_d455_gazebo_description`

4. **Any Errors:**
   - Copy and paste any error messages

---

## 🎉 Ready to Run!

The package is complete and ready for building. Start with Step 1 above and work through the validation tests. Hold off on the visual tests (Option A, B, C) unless you want to verify the package is working correctly.

**Package Location:**
```
/home/tele/robotics/omx_vnc_ws/src/realsense_d455_gazebo_description/
```

**Files Created:** 23 files across 7 directories (see tree output above)

**Good luck! Run the commands and report back with the results! 🚀**
