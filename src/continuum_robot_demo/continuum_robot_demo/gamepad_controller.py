from math import atan2, pi, sqrt, sin, cos
from typing import Callable, Tuple

import rclpy
from rclpy.node import Node

from std_msgs.msg import Float64MultiArray

import pygame

DT: float = 0.01  # s
SPEED_FACTOR: float = 0.7
DEADZONE: float = 0.15


def filter(value: Tuple[float, float]) -> Tuple[float, float]:
    (r, phi) = value
    if r < DEADZONE:
        return (0.0, 0.0)
    return (r, phi)


def cart_to_polar(value: Tuple[float, float]) -> Tuple[float, float]:
    (x, y) = value
    return (sqrt(x**2 + y**2), atan2(y, x))


def polar_to_cart(value: Tuple[float, float]) -> Tuple[float, float]:
    (r, phi) = value
    return (r * cos(phi), r * sin(phi))


def change_polar_with_polar_vel(
    pos: Tuple[float, float], vel: Tuple[float, float], dt: float
) -> Tuple[float, float]:
    (pos_x, pos_y) = polar_to_cart(pos)
    (vel_x, vel_y) = polar_to_cart(vel)
    return cart_to_polar(
        (
            pos_x + vel_x * dt * SPEED_FACTOR,
            pos_y + vel_y * dt * SPEED_FACTOR,
        )
    )


class GamepadControlledRobot:
    kappa: float = 0.01
    phi: float = 0.0
    l: float = 0.27

    def __init__(self, node: Node, name: str) -> None:
        self.publisher = node.create_publisher(
            Float64MultiArray, f"/{name}_forward_controller/commands", 10
        )

    def run(self, position: Tuple[float, float]):
        position_filter = filter(cart_to_polar(position))
        (self.kappa, self.phi) = change_polar_with_polar_vel(
            (self.kappa, self.phi), position_filter, DT
        )
        self.kappa = min(self.kappa, 3.0)
        self.publish_state()

    def publish_state(self):
        msg = Float64MultiArray()
        msg.data = [
            self.kappa,
            self.phi,
            self.l,
        ]
        self.publisher.publish(msg)

    def home(self):
        self.kappa = 0


class GamepadController(Node):
    def __init__(self):
        super().__init__("forward_controller_demo_node")

        # Setup timer
        timer_period = 0.01  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

        # Setup Joystick
        pygame.init()
        pygame.joystick.init()
        self.gamepad = pygame.joystick.Joystick(0)
        # Setup robots
        self.segment_1 = GamepadControlledRobot(self, "softrobot_2")
        self.segment_2 = GamepadControlledRobot(self, "softrobot_3")

    def timer_callback(self):
        pygame.event.pump()

        if self.gamepad.get_button(0):
            self.segment_1.home()

        if self.gamepad.get_button(1):
            self.segment_2.home()

        self.segment_1.run(self.joystick_right())
        self.segment_2.run(self.joystick_left())

    def joystick_left(self):
        return (self.gamepad.get_axis(0), self.gamepad.get_axis(1))

    def joystick_right(self):
        return (self.gamepad.get_axis(3), self.gamepad.get_axis(4))

    def quit(self):
        pygame.quit()


def main(args=None):
    rclpy.init(args=args)

    node = GamepadController()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    print("Shutting down node")
    node.quit()

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
