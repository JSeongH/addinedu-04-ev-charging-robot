import rclpy as rp
from rclpy.node import Node
from std_msgs.msg import String

import serial
import time
import keyboard


class RemoteControll(Node):

    def __init__(self):
        super().__init__('arduino_remote_control')
        # self.microwave_publisher = self.create_publisher(String, '/dist_data', 10)
        self.led_publisher_ = self.create_subscription(String, '/led_control', self.timer_callback, 10)
        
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


    def timer_callback(self):
        if keyboard.is_pressed('j'):
            self.Lcmd_ = not self.Lcmd_
            self.Rcmd_ = False
            
        elif keyboard.is_pressed('l'):
            self.Rcmd_ = not self.Rcmd_
            self.Lcmd_ = False

        elif keyboard.is_pressed('k'):
            self.warn_ = not self.warn_
            self.Rcmd_ = False
            self.Lcmd_ = False

        
        if self.Lcmd:
            self.LED_ONOFF(self.cmd['left_led_on'])
            self.get_logger().info("Left LED ON")

        elif self.Rcmd_:
            self.LED_ONOFF(self.cmd['right_led_on'])
            self.get_logger().info("Right LED ON")

        elif self.warn_:
            self.LED_ONOFF(self.cmd['warnning'])
            self.get_logger().info("!!WARNNING!!")
        
        elif self.Lcmd == False:
            self.LED_ONOFF(self.cmd['left_led_off'])
            self.get_logger().info("Left LED OFF")

        elif self.Rcmd_ == False:
            self.LED_ONOFF(self.cmd['right_led_off'])
            self.get_logger().info("Right LED OFF")

        elif self.warn_ == False:
            self.LED_ONOFF(self.cmd['safty'])
            self.get_logger().info("It's Not Warnning")


    def LED_ONOFF(self, cmd):
        led_cmd = cmd.encode()
        self.arduino.write(led_cmd)


def main(args=None):
    rp.init(args=args)

    sensor_controll = RemoteControll()
    rp.spin(sensor_controll)

    sensor_controll.destroy_node()
    rp.shutdown()


if __name__ == '__main__':
    main()

    