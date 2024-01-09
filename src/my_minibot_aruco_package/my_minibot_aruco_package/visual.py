import numpy as np
import cv2
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import CompressedImage
class CompressedImageSubscriber(Node):
    def __init__(self):
        super().__init__('compressed_image_subscriber')
        self.subscription = self.create_subscription(
            CompressedImage,
            'image_raw/compressed',
            self.image_callback,
            10)
    def image_callback(self, data):
        # 압축 해제하여 이미지 데이터를 numpy 배열로 변환
        np_arr = np.frombuffer(data.data, np.uint8)
        image_np = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)  # cv2.IMREAD_COLOR는 이미지를 컬러로 읽기 위한 플래그입니다.
        # OpenCV를 사용하여 이미지를 표시
        cv2.imshow("Compressed Image", image_np)
        cv2.waitKey(1)  # OpenCV 창이 바로 닫히지 않도록 1밀리초 대기
def main(args=None):
    rclpy.init(args=args)
    node = CompressedImageSubscriber()
    rclpy.spin(node)
    # 프로그램 종료 시 OpenCV 창을 정리
    cv2.destroyAllWindows()
    rclpy.shutdown()
if __name__ == '__main__':
    main()


def main(args=None):
    rclpy.init(args=args)
    image_subscriber = CompressedImageSubscriber()
    rclpy.spin(image_subscriber)
    image_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
