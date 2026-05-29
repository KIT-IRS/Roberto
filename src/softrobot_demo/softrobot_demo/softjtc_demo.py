from math import pi
import time

import rclpy
from rclpy.node import Node
from rclpy.duration import Duration

from softrobot_msgs.msg import Kappa, SoftrobotTrajectory, SoftrobotTrajectoryPoint


class SoftjointTrajectoryControllerDemo(Node):
    def __init__(self):
        super().__init__("softjoint_trajectory_controller_demo_node")
        self.publisher_ = self.create_publisher(
            SoftrobotTrajectory, "/softjoint_trajectory_controller/commands", 10
        )

        self.send_trajectory()

    def send_trajectory(self):
        l = 0.27

        traj_msg = SoftrobotTrajectory()
        traj_msg.header.stamp = self.get_clock().now().to_msg()
        traj_msg.joint_names = [
            "softrobot_2",
            "softrobot_3",
            "softrobot_1",
        ]

        point_msg = SoftrobotTrajectoryPoint()
        point_msg.kappa = [Kappa(kappa=0.0), Kappa(kappa=0.0), Kappa(kappa=0.0)]
        point_msg.phi = [0.0] * 3
        point_msg.l = [l] * 3
        traj_msg.points.append(point_msg)

        point_msg = SoftrobotTrajectoryPoint()
        point_msg.time_from_start = Duration(seconds=5).to_msg()
        point_msg.kappa = [Kappa(kappa=1.0), Kappa(kappa=3.0), Kappa(kappa=3.0)]
        point_msg.phi = [0.0] * 3
        point_msg.l = [l] * 3
        traj_msg.points.append(point_msg)

        point_msg = SoftrobotTrajectoryPoint()
        point_msg.time_from_start = Duration(seconds=10).to_msg()
        point_msg.kappa = [Kappa(kappa=1.0), Kappa(kappa=0.0), Kappa(kappa=0.0)]
        point_msg.phi = [2 / 3 * pi] * 3
        point_msg.l = [l] * 3
        traj_msg.points.append(point_msg)

        point_msg = SoftrobotTrajectoryPoint()
        point_msg.time_from_start = Duration(seconds=15).to_msg()
        point_msg.kappa = [Kappa(kappa=1.0), Kappa(kappa=0.0), Kappa(kappa=0.0)]
        point_msg.phi = [4 / 3 * pi] * 3
        point_msg.l = [l] * 3
        traj_msg.points.append(point_msg)

        point_msg = SoftrobotTrajectoryPoint()
        point_msg.time_from_start = Duration(seconds=20).to_msg()
        point_msg.kappa = [Kappa(kappa=3.0), Kappa(kappa=0.0), Kappa(kappa=0.0)]
        point_msg.phi = [6 / 3 * pi] * 3
        point_msg.l = [l] * 3
        traj_msg.points.append(point_msg)

        point_msg = SoftrobotTrajectoryPoint()
        point_msg.time_from_start = Duration(seconds=25).to_msg()
        point_msg.kappa = [Kappa(kappa=1.0), Kappa(kappa=3.0), Kappa(kappa=3.0)]
        point_msg.phi = [pi] * 3
        point_msg.l = [l] * 3
        traj_msg.points.append(point_msg)

        point_msg = SoftrobotTrajectoryPoint()
        point_msg.time_from_start = Duration(seconds=30).to_msg()
        point_msg.kappa = [Kappa(kappa=3.0), Kappa(kappa=0.0), Kappa(kappa=0.0)]
        point_msg.phi = [6 / 3 * pi] * 3
        point_msg.l = [l] * 3
        traj_msg.points.append(point_msg)

        point_msg = SoftrobotTrajectoryPoint()
        point_msg.time_from_start = Duration(seconds=35).to_msg()
        point_msg.kappa = [Kappa(kappa=0.0), Kappa(kappa=0.0), Kappa(kappa=0.0)]
        point_msg.phi = [0.0] * 3
        point_msg.l = [l] * 3
        traj_msg.points.append(point_msg)

        self.publisher_.publish(traj_msg)


def main(args=None):
    rclpy.init(args=args)

    sjtc_demo = SoftjointTrajectoryControllerDemo()

    # rclpy.spin(sjtc_demo)
    time.sleep(1)
    sjtc_demo.send_trajectory()
    time.sleep(1)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    sjtc_demo.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
