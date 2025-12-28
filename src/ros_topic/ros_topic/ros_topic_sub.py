import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class MinimalSubscriber(Node):

    def __init__(self):
        super().__init__('minimal_subscriber')
        # 서브스크라이버 생성: (메시지 타입, 토픽 이름, 콜백 함수, 큐 사이즈)
        self.subscription = self.create_subscription(
            String,
            'topic_py',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning (변수 미사용 경고 방지)

    def listener_callback(self, msg):
        # 메시지를 수신했을 때 실행되는 콜백 함수
        self.get_logger().info('I heard: "%s"' % msg.data)


def main(args=None):
    rclpy.init(args=args)

    minimal_subscriber = MinimalSubscriber()

    rclpy.spin(minimal_subscriber)

    # 노드 종료 처리
    minimal_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
