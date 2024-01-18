import cv2
import numpy as np
import rclpy
from rclpy.node import Node
# from sensor_msgs.msg import Image
from sensor_msgs.msg import CompressedImage

from cv_bridge import CvBridge
# from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSHistoryPolicy, Duration



class CamSubscriber(Node):
    
    def __init__(self):
        super().__init__('cam_subscripber')

        # qos_profile = QoSProfile(
                        # depth=10,
                        # reliability=QoSReliabilityPolicy.RMW_QOS_POLICY_RELIABILITY_RELIABLE,
                        # history=QoSHistoryPolicy.RMW_QOS_POLICY_HISTORY_KEEP_LAST,
                        # deadline=Duration(seconds=0, nanoseconds=100000000),  # 예: 100ms의 데드라인
                        # )

        self.bridge_ = CvBridge()
        self.image_subscriber_ = self.create_subscription(CompressedImage, '/image_raw/compressed', self.image_callback, 10)

    
    def image_callback(self, msg):
        # self.get_logger().info(f"받은 이미지의 인코딩: {msg}")
        try:
            # ROS 이미지 메시지를 OpenCV 이미지로 변환

            arr = np.frombuffer(msg.data, np.uint8)  # 수신 받은 데이터를 numpy 배열로 변환.
            img = cv2.imdecode(arr, cv2.IMREAD_COLOR) 
        

            # 처리된 이미지를 표시 (옵션)
            cv2.imshow("Processed Image", img)
            cv2.waitKey(1)

            # cv_image = self.bridge_.imgmsg_to_cv2(msg, 'bgr8')

            # # 이미지를 화면에 표시
            # cv2.imshow("Image from ROS", cv_image)
            # cv2.waitKey(1)

        except Exception as e:
            self.get_logger().error(f'Error in listener_callback: {e}')



def main(args=None):
    rclpy.init(args=args)
    cam_subscriber_node = CamSubscriber()
    rclpy.spin(cam_subscriber_node)

    # Shutdown and clean up
    cam_subscriber_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()