# compressed_to_raw_cpu

CPU-only Pillow-based converter that subscribes to `sensor_msgs/CompressedImage` and publishes `sensor_msgs/Image`.

## Requirements

- ROS (tested with Noetic) with `rospy` and `sensor_msgs`
- Python3 with `Pillow` and `numpy`

## Usage

```bash
pip3 install --user pillow numpy
catkin_make
source devel/setup.bash
roslaunch compressed_to_raw_cpu compressed_to_raw.launch
```

Set `_in_topic`, `_out_topic`, and `_encoding` parameters as needed, e.g. `rosrun compressed_to_raw_cpu compressed_to_raw.py _encoding:=bgr8`.
