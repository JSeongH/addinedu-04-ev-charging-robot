import cv2
import numpy as np
import threading
import rclpy
import socket
from rclpy.node import Node
from std_msgs.msg import String
from sensor_msgs.msg import Image
from cv_bridge import CvBridge


class MyClient(Node):

    def __init__(self):
        super().__init__('my_client')
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_address = ('192.168.1.7', 3306)
        self.connect_to_server()

        self.create_subscription(String, 'server_response', self.recv_data, 10)
        self.publisher_ = self.create_publisher(String, 'client_input', 10)

        self.publisher = self.create_publisher(Image, 'video_cam', 10)
        self.bridge = CvBridge()
        self.cap = cv2.VideoCapture(0) 


        # 쓰레드 시작
        self.camera_thread = threading.Thread(target=self.camera_callback)
        self.camera_thread.daemon = True
        self.camera_thread.start()


    def connect_to_server(self):
        try:
            self.client_socket.connect(self.server_address)
            self.get_logger().info('Connected to the server')
        except Exception as e:
            self.get_logger().error(f'Failed to connect to the server: {str(e)}')
            self.client_socket.close()
            rclpy.shutdown()
            exit(1)


    def recv_data(self, msg):
        response = msg.data
        self.get_logger().info(f'Server response: {response}')


    def run(self):
        while True:
            message = input("Enter a message: ")
            if message == "quit":
                self.client_socket.close()
                rclpy.shutdown()
                exit(0)
            self.client_socket.send(message.encode())
            self.get_logger().info(f'Sent message to server: {message}')


    def camera_callback(self):
        while rclpy.ok():
            ret, frame = self.cap.read()

            if ret:
                img = self.bridge.cv2_to_imgmsg(frame, 'bgr8')
                self.publisher.publish(img)
                # cv2.imshow('video', frame)
                cv2.waitKey(1)


def main(args=None):
    rclpy.init(args=args)
    client_node = MyClient()
    client_node.run()
    rclpy.spin(client_node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
