import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import threading



class camPublisher(Node) :
    def __init__(self) :
        super().__init__('cam_publisher')
        self.publisher = self.create_publisher(Image, 'video_cam', 10)
        self.bridge = CvBridge()
        self.cap = cv2.VideoCapture(0) 


        # 쓰레드 시작
        self.camera_thread = threading.Thread(target=self.camera_callback)
        self.camera_thread.daemon = True
        self.camera_thread.start()


    def camera_callback(self):
        while rclpy.ok():
            ret, frame = self.cap.read()

            if ret:
                fra = self.bridge.cv2_to_imgmsg(frame)
                self.publisher.publish(fra)
                cv2.imshow('droidcamframe', frame)
                cv2.waitKey(2)
                # self.get_logger().info('Publishing Droidcam Image')



def main(args=None):
    rclpy.init(args=args)
    node = camPublisher()

    try :
        rclpy.spin(node)

    except KeyboardInterrupt :
        node.get_logger().info('Publish Stopped')

    finally :
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__' :
  main()
