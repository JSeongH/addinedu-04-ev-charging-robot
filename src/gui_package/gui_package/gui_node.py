import sys
import rclpy as rp
from rclpy.node import Node
from sensor_msgs.msg import CompressedImage
import cv2
import numpy as np
from PyQt5 import uic
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

from_class = uic.loadUiType("/home/wintercamo/gui_study/src/gui_package/gui_package/gui_node.ui")[0]

class PiCamSubscriber(Node):
    def __init__(self):
        super().__init__('pi_cam_subscriber')
        self.subscription = self.create_subscription(
            CompressedImage,
            'image_raw/compressed',
            self.listener_callback,
            10)
        # self.subscription

    def listener_callback(self, msg):
        arr = np.frombuffer(msg.data, np.uint8)
        img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
        cv2.cvtColor(img, cv2.COLOR_BGR2RGB, img)
        h, w, c = img.shape
        bytesPerLine = 3 * w
        q_img = QImage(img.data, w, h, bytesPerLine, QImage.Format_RGB888)
        QCoreApplication.postEvent(window, ImageEvent(q_img))

class ImageEvent(QEvent):
    EVENT_TYPE = QEvent.Type(QEvent.registerEventType())

    def __init__(self, img):
        super().__init__(ImageEvent.EVENT_TYPE)
        self.img = img

class CameraThread(QThread):
    def __init__(self, node):
        super().__init__()
        self.node = node

    def run(self):
        rp.spin(self.node)

class windowClass(QMainWindow, from_class):
    def __init__(self):
        super().__init__()
        self.setupUi(self)  # UI 설정
        self.setWindowTitle('PiKaChu Manager')

        self.node = PiCamSubscriber()
        self.cam_thread = CameraThread(self.node)
        self.cam_thread.start()

        # QLabel 찾기 - Qt Designer에서 정의한 라벨 이름을 사용하세요.
        self.imageLabel = self.findChild(QLabel, 'display')

        battery_icon_100 = QPixmap('/home/wintercamo/gui_study/src/gui_package/resource/battery_100.jpg')
        battery_icon_100 = battery_icon_100.scaled(self.battery1.size(), Qt.KeepAspectRatio)

        pika1_img = QPixmap('/home/wintercamo/gui_study/src/gui_package/resource/SNOW_20240108_171332_671.jpg')
        pika1_img = pika1_img.scaled(self.pika1.size(), Qt.KeepAspectRatio)

        # pika2_img = QPixmap('/home/wintercamo/gui_study/src/gui_package/resource/down.png')
        # pika2_img = pika2_img.scaled(self.battery1.size(), Qt.KeepAspectRatio)

        self.battery1.setPixmap(battery_icon_100)
        self.battery2.setPixmap(battery_icon_100)
        self.battery3.setPixmap(battery_icon_100)
        self.battery4.setPixmap(battery_icon_100)
        self.pika1.setPixmap(pika1_img)
        # self.pika2.setPixmap(pika2_img)

    def customEvent(self, event):
        if event.type() == ImageEvent.EVENT_TYPE:
            self.setImage(event.img)

    def setImage(self, img):
        self.imageLabel.setPixmap(QPixmap.fromImage(img))

def main():
    rp.init(args=None)
    app = QApplication(sys.argv)
    global window 
    window = windowClass()
    window.show()
    exit_code = app.exec_()
    rp.shutdown()
    sys.exit(exit_code)

if __name__ == '__main__':
    main()