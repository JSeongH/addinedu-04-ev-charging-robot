import rclpy as rp
from rclpy.node import Node
from std_msgs.msg import String
from pynput import keyboard

from final_project_msgs.srv import sensor_config

import serial
import time


class RemoteControll(Node):

    def __init__(self):
        super().__init__('arduino_remote_control')
        self.srv = self.create_service(sensor_config, 'Led_control', self.check_keyboard_input)
        
        self.cmd = {'left_led_on' : "LH",
                    'left_led_off' : "LL",
                    'right_led_on' : "RH",
                    'right_led_off' : "RL",
                    'warnning' : "WARN",
                    'safty' : "END"}
        
        self.Lcmd_ = False
        self.Rcmd_ = False
        self.warn_ = False

        self.declare_parameter('arduino_port', '/dev/ttyACM0')
        self.declare_parameter('baud_rate', 9600)

        arduino_port_ = self.get_parameter('arduino_port').value
        baud_rate_ = self.get_parameter('baud_rate').value

        self.arduino = serial.Serial(arduino_port_, baud_rate_)
        time.sleep(3)
        self.get_logger().info("----아두이노 연결 성공----")

        time_period = 0.1
        self.time = self.create_timer(time_period, self.control_callback)


    def control_callback(self):
        if self.Lcmd:
            self.led_onoff(self.cmd['left_led_on'])
            self.get_logger().info("Left LED ON")

        elif self.Rcmd_:
            self.led_onoff(self.cmd['right_led_on'])
            self.get_logger().info("Right LED ON")

        elif self.warn_:
            self.led_onoff(self.cmd['warnning'])
            self.get_logger().info("!!WARNNING!!")
        
        elif self.Lcmd == False:
            self.led_onoff(self.cmd['left_led_off'])
            self.get_logger().info("Left LED OFF")

        elif self.Rcmd_ == False:
            self.led_onoff(self.cmd['right_led_off'])
            self.get_logger().info("Right LED OFF")

        elif self.warn_ == False:
            self.led_onoff(self.cmd['safty'])
            self.get_logger().info("It's Not Warnning")


    def led_onoff(self, cmd):
        led_cmd = cmd.encode()
        self.arduino.write(led_cmd)


    def check_keyboard_input(self, request, response):
        try:
            # 좌측 LED (방향 지시등)
            if request.cmd == 'j':
                self.Lcmd_ = not self.Lcmd_
                self.Rcmd_ = False
            
            # 우측 LED (방향 지시등)
            elif request.cmd == 'l':
                self.Rcmd_ = not self.Rcmd_
                self.Lcmd_ = False

            # 양측 LED (비상 깜빡이)
            elif request.cmd == 'h':
                self.warn_ = not self.warn_
                self.Rcmd_ = False
                self.Lcmd_ = False

            # 모터 속도 증가
            elif request.cmd == 'u':
                pass
            
            # 모터 속도 감소
            elif request.cmd == 'j':
                pass

            # 긴급정지
            elif request.cmd == 'i':
                pass

            # 부저 울림 (경적)
            elif request.cmd == 'k':
                pass

        except AttributeError:
            pass



def main(args=None):
    rp.init(args=args)

    sensor_controll = RemoteControll()
    rp.spin(sensor_controll)

    sensor_controll.destroy_node()
    rp.shutdown()


if __name__ == '__main__':
    main()
