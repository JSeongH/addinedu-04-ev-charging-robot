import rclpy as rp
from rclpy.node import Node
from std_msgs.msg import String
from pynput import keyboard


class KeyboardPublisher(Node):

    def __init__(self):
        super().__init__('keyboard_publisher')
        self.publisher_ = self.create_publisher(String, '/keyboard_publish', 10)

    
    def start_keyboard_listener(self):
        # 키보드 입력 확인
        with keyboard.Listener(self.on_press) as listener:
            listener.join()


    def on_press(self, key):
        try:
            # 키 입력 감지
            key_input = key.char

            # 메시지 발행
            msg = String()
            msg.data = key_input
            self.publisher_.publish(msg)
            self.get_logger().info(f"Sent command: {msg.data}")
        except AttributeError:
            pass


def main(args=None):
    rp.init(args=args)
    publish_ = KeyboardPublisher()
    publish_.start_keyboard_listener()
    rp.spin(publish_)

    publish_.destroy_node()
    rp.shutdown()


if __name__ == '__main__':
    main()