cmake_minimum_required(VERSION 3.8)
project(realsense_d455_gazebo_description)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# Find dependencies
find_package(ament_cmake REQUIRED)
find_package(xacro REQUIRED)

# Install directories
install(
  DIRECTORY
    config
    launch
    meshes
    rviz
    urdf
    worlds
  DESTINATION share/${PROJECT_NAME}/
)

# Install examples
install(
  DIRECTORY
    examples
  DESTINATION share/${PROJECT_NAME}/
)

# Install documentation
install(
  FILES
    README.md
  DESTINATION share/${PROJECT_NAME}/
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # Skip copyright check to allow Intel copyright headers
  set(ament_cmake_copyright_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
