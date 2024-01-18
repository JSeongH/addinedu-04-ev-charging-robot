import rclpy
import socket
import threading
from rclpy.node import Node
from std_msgs.msg import String 
from sensor_msgs.msg import Image
# from sensor_msgs.msg import CompressedImage
from cv_bridge import CvBridge
from rclpy.qos import QoSProfile
import cv2
import numpy as np



class CamSubscriber(Node):
    
    def __init__(self):
        super().__init__('cam_subscripber')
        self.bridge = CvBridge()

        self.camera_thread = threading.Thread(target=self.camera_callback)
        self.camera_thread.daemon = True
        self.camera_thread.start()

    
    def camera_callback(self):
        try:
            qos = QoSProfile(depth=10)
            self.image_sub = self.create_subscription(
                Image, 
                '/video_cam',
                # CompressedImage, 
                # '/image_raw/compressed',
                self.image_callback,
                qos)
            self.image = np.empty(shape=[1])

        except Exception as e:
            print(f'Failed to connect to the server: {str(e)}')

    
    def image_callback(self, msg):
        # self.get_logger().info(f"받은 이미지의 인코딩: {msg}")
        try:
            # ROS 이미지 메시지를 OpenCV 이미지로 변환
            # cv_image = self.bridge.imgmsg_to_cv2(data, '8UC3')

            arr = np.frombuffer(msg.data, np.uint8)  # 수신 받은 데이터를 numpy 배열로 변환.
            img = cv2.imdecode(arr, cv2.IMREAD_COLOR) 
        

            # 처리된 이미지를 표시 (옵션)
            cv2.imshow("Processed Image", img)
            cv2.waitKey(1)

        except Exception as e:
            self.get_logger().error(f'Error in listener_callback: {e}')



class MyServer(Node):

    def __init__(self):
        super().__init__('my_server')
        self.client_sockets = []
        self.client_sockets_lock = threading.Lock()
        self.HOST = "192.168.1.7" # 로컬 IP 주소
        self.PORT = 3306
        self.server_socket = None

        self.publisher_ = self.create_publisher(String, 'server_response', 10)

    
    def server_threaded(self):
        self.get_logger().info('server_thread is ready')

        while True:
            try:
                # 서버에서 메시지 입력 받기
                msg = str(input("메시지를 입력해 주세요: "))
                # 연결된 모든 클라이언트에게 메시지 전송
                for client in self.client_sockets:
                    client.sendall(msg.encode())

            except Exception as e:
                self.get_logger().info(f'Error: {e}')
                break
        
        self.server_socket.close()
                


    def client_threaded(self, client_socket, client_address):
        self.get_logger().info(f'Connected by: {client_address[0]}:{client_address[1]}')

        while True:
            try:
                data = client_socket.recv(1024)
                
                if not data:
                    self.get_logger().info(f'Disconnected by {client_address[0]}:{client_address[1]}')
                    break

                self.get_logger().info(f'클라이언트로부터 받은 메시지: {data.decode()}')


            except ConnectionResetError as e:
                self.get_logger().info(f'Disconnected by {client_address[0]}:{client_address[1]}')
                break

        with self.client_sockets_lock:
            if client_socket in self.client_sockets:
                self.client_sockets.remove(client_socket)
                self.get_logger().info(f'남은 클라이언트 수: {len(self.client_sockets)}')

        client_socket.close()


    def run_server(self):
        self.get_logger().info(f'Server Start with IP: {self.HOST}')
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_address = (self.HOST, self.PORT)
        self.server_socket.bind(server_address)
        self.server_socket.listen()

        threading.Thread(target=self.server_threaded).start()

        try:
            while True:
                self.get_logger().info('Wait...')
                client_socket, client_address = self.server_socket.accept()
                self.get_logger().info(f'연결 수락됨: {client_address}')

                with self.client_sockets_lock:
                    self.client_sockets.append(client_socket)
                    threading.Thread(target=self.client_threaded, args=(client_socket, client_address)).start()

                self.get_logger().info(f'참여한 클라이언트 수: {len(self.client_sockets)}')
                response = '서버 연결 성공'
                client_socket.sendall(response.encode())


        except KeyboardInterrupt:
            self.get_logger().info('서버를 종료합니다.')
            for client_socket in self.client_sockets:
                client_socket.close()
            self.server_socket.close()



def main(args=None):
    rclpy.init(args=args)

    # Initialize both nodes
    server_node = MyServer()
    cam_subscriber_node = CamSubscriber()

    # Run the server in a separate thread
    server_thread = threading.Thread(target=server_node.run_server)
    server_thread.start()

    # Spin the CamSubscriber node in the main thread
    rclpy.spin(cam_subscriber_node)

    # Shutdown and clean up
    server_thread.join()
    rclpy.shutdown()

if __name__ == '__main__':
    main()