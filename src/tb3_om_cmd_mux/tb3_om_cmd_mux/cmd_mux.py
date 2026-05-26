from geometry_msgs.msg import Twist
import rclpy
from rclpy.node import Node
from tb3_om_interfaces.srv import GetMode, SetMode


VALID_MODES = {"MANUAL", "ADAS", "E_STOP"}


class CmdMux(Node):
    def __init__(self):
        super().__init__("tb3_om_cmd_mux")
        self.mode = self.declare_parameter("default_mode", "MANUAL").value
        if self.mode not in VALID_MODES:
            self.mode = "MANUAL"

        self.pub = self.create_publisher(Twist, "/cmd_vel", 10)
        self.create_subscription(Twist, "/teleop/cmd_vel", self.teleop_cb, 10)
        self.create_subscription(Twist, "/nav2/cmd_vel", self.nav2_cb, 10)
        self.create_service(SetMode, "/cmd_mux/set_mode", self.set_mode_cb)
        self.create_service(GetMode, "/cmd_mux/get_mode", self.get_mode_cb)
        self.timer = self.create_timer(0.2, self.estop_tick)

    def set_mode_cb(self, request, response):
        mode = request.mode.upper()
        if mode not in VALID_MODES:
            response.success = False
            response.message = f"invalid mode: {request.mode}"
            return response
        self.mode = mode
        if mode == "E_STOP":
            self.pub.publish(Twist())
        response.success = True
        response.message = f"mode={mode}"
        self.get_logger().info(response.message)
        return response

    def get_mode_cb(self, _request, response):
        response.mode = self.mode
        return response

    def teleop_cb(self, msg):
        if self.mode == "MANUAL":
            self.pub.publish(msg)

    def nav2_cb(self, msg):
        if self.mode == "ADAS":
            self.pub.publish(msg)

    def estop_tick(self):
        if self.mode == "E_STOP":
            self.pub.publish(Twist())


def main():
    rclpy.init()
    node = CmdMux()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
