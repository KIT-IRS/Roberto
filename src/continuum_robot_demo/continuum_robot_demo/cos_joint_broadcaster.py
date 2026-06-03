import rclpy
from rclpy.node import Node

from std_msgs.msg import String
from softrobot_msgs.msg import SoftrobotJointState, Kappa


class MinimalPublisher(Node):
    def __init__(self):
        super().__init__("minimal_publisher")
        self.publisher_ = self.create_publisher(
            SoftrobotJointState, "/soft_joint_states", 10
        )
        timer_period = 0.01  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0.0

    def timer_callback(self):
        msg = SoftrobotJointState()
        msg.names = ["softrobot_1", "softrobot_2", "softrobot_3"]
        msg.kappa = [Kappa(kappa=3.0)] * 3
        msg.phi = [self.i, 120 / 180 * 3.141 - self.i, -120 / 180 * 3.141 + self.i]
        msg.l = [0.3, 0.3, 0.3]
        self.publisher_.publish(msg)
        self.i += 0.005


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
