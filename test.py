import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TwistStamped
from nav_msgs.msg import Odometry
from minibot_interfaces.msg import RobotState
from datetime import datetime

class SubscriberNode(Node):

    def __init__(self):
        super().__init__('multi_topic_subscriber')

        # 기본 QoS 프로파일을 사용하는 토픽들
        self.create_subscription(
            TwistStamped,
            '/base_controller/cmd_vel_out',
            self.cmd_vel_out_callback,
            10)

        self.create_subscription(
            Odometry,
            '/base_controller/odom',
            self.odom_callback,
            10)

        self.create_subscription(
            RobotState,
            '/minibot_io_controller/robot_state',
            self.robot_state_callback,
            10)


    def cmd_vel_out_callback(self, msg):
        # 시간 변환
        timestamp_sec = msg.header.stamp.sec
        timestamp_nsec = msg.header.stamp.nanosec
        readable_timestamp = datetime.fromtimestamp(timestamp_sec + timestamp_nsec / 1e9).strftime('%Y-%m-%d %H:%M:%S')

        # linear와 angular 속성 추출
        linear = msg.twist.linear
        angular = msg.twist.angular

        # 로그 메시지 출력
        self.get_logger().info(
            f'Timestamp: {readable_timestamp},'
            f'cmd_Linear: x={linear.x:.2f}, y={linear.y:.2f}, z={linear.z:.2f}, '
            f'cmd_Angular: x={angular.x:.2f}, y={angular.y:.2f}, z={angular.z:.2f}')
        print('a')
        

    def odom_callback(self, msg):
        position = msg.pose.pose.position
        orientation = msg.pose.pose.orientation
        self.get_logger().info(
            'odom_Pos: x=%.2f, y=%.2f, z=%.2f, odom_Orient: x=%.2f, y=%.2f, z=%.2f, w=%.2f' % 
            (position.x, position.y, position.z, orientation.x, orientation.y, orientation.z, orientation.w))
        print('b')

    def robot_state_callback(self, msg): 
        enable_motor = msg.enable_motor
        left_lamp = msg.left_lamp
        right_lamp = msg.right_lamp

        # 로그 메시지 출력
        self.get_logger().info(
            f'Robot State - Enable Motor: {enable_motor}, Left Lamp: {left_lamp}, Right Lamp: {right_lamp}')
        print('c')


def main(args=None):
    rclpy.init(args=args)
    node = SubscriberNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()