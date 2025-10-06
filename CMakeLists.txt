cmake_minimum_required(VERSION 3.0.2)
project(compressed_to_raw_cpu)

find_package(catkin REQUIRED COMPONENTS
  rospy
  sensor_msgs
)

catkin_package()

catkin_install_python(PROGRAMS
  scripts/compressed_to_raw.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
