import rclpy
from rclpy.node import Node
from std_msgs.msg import String

import serial
import time

class KeyboardSubscriber(Node):

    def __init__(self):
        super().__init__('keyboard_subscriber')
        self.subscriber_ = self.create_subscription(String, '/keyboard_publish', self.keyboard_listener, 10)

        self.move_cmd = {'front': "w",
                         'back' : "s",
                         'left' : "a",
                         'right' : "d",
                         }

        self.led_cmd = {'left_led_on' : "j",
                        'led_off' : "k",
                        'right_led_on' : "l",
                        'warnning' : ";",
                        }
        
        self.others_cmd = {'buzzer' : "i",
                           'speed_up' : "u",
                           'speed_down' : "o",
                           'distance' : "h",
                           'motor_stop' : "m",
                           }
        
        self.warn_count = 0

        self.declare_parameter('arduino_port', '/dev/ttyACM0')
        self.declare_parameter('baud_rate', 115200)

        arduino_port_ = self.get_parameter('arduino_port').value
        baud_rate_ = self.get_parameter('baud_rate').value

        self.arduino = serial.Serial(arduino_port_, baud_rate_)
        time.sleep(3)
        self.get_logger().info("----아두이노 연결 성공----")

    
    def keyboard_listener(self, msg):
        # 이동  
        if msg.data == 'w':
            self.get_logger().info('전진')
            self.command_to_arduino(self.move_cmd['front'])
        
        elif msg.data == 's':
            self.get_logger().info('후진')
            self.command_to_arduino(self.move_cmd['back'])

        elif msg.data == 'a':
            self.get_logger().info('좌회전')
            self.command_to_arduino(self.move_cmd['left'])

        elif msg.data == 'd':
            self.get_logger().info('우회전')
            self.command_to_arduino(self.move_cmd['right'])

        # 방향 지시등 & 비상등
        elif msg.data == 'j':
            self.get_logger().info('좌향등 On')
            self.command_to_arduino(self.led_cmd['left_led_on'])


        elif msg.data == 'l':
            self.get_logger().info('우향등 On')
            self.command_to_arduino(self.led_cmd['right_led_on'])


        elif msg.data == 'k':
            self.get_logger().info('방향지시등 OFF')
            self.command_to_arduino(self.led_cmd['led_off'])


        elif msg.data == ';':
            if self.warn_count == 0:
                self.get_logger().info('경고등 ON')
                self.command_to_arduino(self.led_cmd['warnning'])
                self.warn_count += 1
            
            else:
                self.get_logger().info('경고등 OFF')
                self.command_to_arduino(self.led_cmd['warnning'])
                self.warn_count = 0

        # 부저
        elif msg.data == 'i':
            self.get_logger().info('경적')
            self.command_to_arduino(self.others_cmd['buzzer'])

        # 모터 속도 증감
        elif msg.data == 'u':
            self.get_logger().info('속도증가')
            self.command_to_arduino(self.others_cmd['speed_up'])

        elif msg.data == 'o':
            self.get_logger().info('속도감소')
            self.command_to_arduino(self.others_cmd['speed_down'])

        # 초음파 센서로 거리 측정
        elif msg.data == 'h':
            self.get_logger().info('거리측정')
            self.command_to_arduino(self.others_cmd['distance'])

        # 모터 정지
        elif msg.data == 'm':
            self.get_logger().info('정지')
            self.command_to_arduino(self.others_cmd['motor_stop'])


    def command_to_arduino(self, cmd):
        arduino_cmd = cmd.encode()
        self.arduino.write(arduino_cmd)


def main(args=None):
    rclpy.init(args=args)
    subscribe_ = KeyboardSubscriber()
    rclpy.spin(subscribe_)

    subscribe_.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()