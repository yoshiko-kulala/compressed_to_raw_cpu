#!/usr/bin/env python3
"""ROS node converting sensor_msgs/CompressedImage to sensor_msgs/Image using Pillow."""

import io
import rospy
import numpy as np
from PIL import Image as PILImage
from sensor_msgs.msg import Image, CompressedImage


class CompressedToRawCPU:
    def __init__(self):
        self.in_topic = rospy.get_param("~in_topic", "/camera/image/compressed")
        self.out_topic = rospy.get_param("~out_topic", "/camera/image_raw")
        self.encoding = rospy.get_param("~encoding", "rgb8")
        self.queue = rospy.get_param("~queue_size", 1)
        self.buff_size = rospy.get_param("~buff_size", 2**22)

        if self.encoding not in ("rgb8", "bgr8"):
            raise ValueError("encoding must be 'rgb8' or 'bgr8'")

        self.pub = rospy.Publisher(self.out_topic, Image, queue_size=self.queue)
        self.sub = rospy.Subscriber(
            self.in_topic,
            CompressedImage,
            self._callback,
            queue_size=self.queue,
            buff_size=self.buff_size,
        )

        rospy.loginfo(
            "[compressed_to_raw_cpu] in: %s out: %s encoding: %s",
            self.in_topic,
            self.out_topic,
            self.encoding,
        )

    def _callback(self, msg):
        try:
            pil = PILImage.open(io.BytesIO(msg.data))
            pil = pil.convert("RGB")
            arr = np.array(pil)

            if self.encoding == "bgr8":
                arr = arr[:, :, ::-1]

            out = Image()
            out.header = msg.header
            out.height, out.width = arr.shape[:2]
            out.encoding = self.encoding
            out.is_bigendian = 0
            out.step = out.width * 3
            out.data = arr.tobytes()

            self.pub.publish(out)
        except Exception as exc:  # avoid spamming logs with the same failure
            rospy.logwarn_throttle(1.0, "[compressed_to_raw_cpu] decode error: %s", exc)


def main():
    rospy.init_node("compressed_to_raw_cpu")
    _ = CompressedToRawCPU()
    rospy.spin()


if __name__ == "__main__":
    main()
