import rclpy as rp
from rclpy.node import Node
from std_msgs.msg import String
from pynput import keyboard



class TeleopKeyboard(Node):

    def __init__(self):
        super().__init__('keyboard_publisher')
        self.publisher_ = self.create_publisher(String, '/keyboard_input', 10)

    def on_press(self, key):
        # 키보드 입력 처리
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

    def start_keyboard_listener(self):
        # 키보드 입력 확인
        with keyboard.Listener(on_press=self.on_press) as listener:
            listener.join()



def main(args=None):
    rp.init(args=args)
    teleop_node = TeleopKeyboard()
    teleop_node.start_keyboard_listener()
    rp.spin(teleop_node)

    teleop_node.destroy_node()
    rp.shutdown()

if __name__ == '__main__':
    main()