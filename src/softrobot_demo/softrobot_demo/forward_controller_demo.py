from math import pi

import rclpy
from rclpy.node import Node

from std_msgs.msg import Float64MultiArray


class MinimalPublisher(Node):
    def __init__(self):
        super().__init__("forward_controller_demo_node")
        self.publisher_1 = self.create_publisher(
            Float64MultiArray, "/softrobot_1_forward_controller/commands", 10
        )
        self.publisher_2 = self.create_publisher(
            Float64MultiArray, "/softrobot_2_forward_controller/commands", 10
        )
        self.publisher_3 = self.create_publisher(
            Float64MultiArray, "/softrobot_3_forward_controller/commands", 10
        )
        timer_period = 0.01  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0.0

    def timer_callback(self):
        kappa = 3.0
        l = 0.27

        msg = Float64MultiArray()
        msg.data = [
            kappa,
            self.i,
            l,
        ]
        self.publisher_1.publish(msg)

        msg = Float64MultiArray()
        msg.data = [
            kappa,
            120 / 180 * pi - self.i,
            l,
        ]
        self.publisher_2.publish(msg)

        msg = Float64MultiArray()
        msg.data = [
            kappa,
            -120 / 180 * pi + self.i,
            l,
        ]
        self.publisher_3.publish(msg)

        self.i += 0.001


def main(args=None):
    rclpy.init(args=args)

    minimal_publisher = MinimalPublisher()

    rclpy.spin(minimal_publisher)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
