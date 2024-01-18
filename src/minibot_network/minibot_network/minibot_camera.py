import cv2
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSHistoryPolicy, Duration
from cv_bridge import CvBridge


class MyClient(Node):

    def __init__(self):
        super().__init__('minibot_camera_node')

        qos_profile = QoSProfile(
                        depth=10,
                        reliability=QoSReliabilityPolicy.RMW_QOS_POLICY_RELIABILITY_RELIABLE,
                        history=QoSHistoryPolicy.RMW_QOS_POLICY_HISTORY_KEEP_LAST,
                        deadline=Duration(seconds=0, nanoseconds=100000000),   # 예: 100ms의 데드라인
                        ) 
        self.publisher_ = self.create_publisher(Image, 'video_cam', qos_profile)
        self.bridge_ = CvBridge()
        self.cap_ = cv2.VideoCapture(0) 

        self.camera_callback()


    def camera_callback(self):
        while rclpy.ok():
            ret, frame = self.cap_.read()

            if ret:
                image = self.bridge_.cv2_to_imgmsg(frame, 'bgr8')
                self.publisher_.publish(image)
                cv2.waitKey(1)


def main(args=None):
    rclpy.init(args=args)
    client_node = MyClient()
    rclpy.spin(client_node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
