from geometry_msgs.msg import Twist
import rclpy
from rclpy.node import Node
from tb3_om_interfaces.srv import GetMode, SetMode

from tb3_om_cmd_mux.application.cmd_mux_reducer import CmdMuxReducer, Effect
from tb3_om_cmd_mux.domain.modes import Source


class CmdMuxNode(Node):
    def __init__(self):
        super().__init__("tb3_om_cmd_mux")
        default_mode = self.declare_parameter("default_mode", "MANUAL").value
        teleop_topic = self.declare_parameter("teleop_topic", "/teleop/cmd_vel").value
        nav2_topic = self.declare_parameter("nav2_topic", "/nav2/cmd_vel").value
        output_topic = self.declare_parameter("output_topic", "/cmd_vel").value
        estop_period = self.declare_parameter("estop_publish_period_sec", 0.2).value
        timeout = self.declare_parameter("command_timeout_sec", 0.5).value

        self.reducer = CmdMuxReducer(
            default_mode=default_mode,
            command_timeout_sec=timeout,
        )
        self.pub = self.create_publisher(Twist, output_topic, 10)
        self.last_teleop_msg = Twist()
        self.last_nav2_msg = Twist()

        self.create_subscription(Twist, teleop_topic, self.teleop_cb, 10)
        self.create_subscription(Twist, nav2_topic, self.nav2_cb, 10)
        self.create_service(SetMode, "/cmd_mux/set_mode", self.set_mode_cb)
        self.create_service(GetMode, "/cmd_mux/get_mode", self.get_mode_cb)
        self.timer = self.create_timer(estop_period, self.timer_cb)

    def now_sec(self) -> float:
        return self.get_clock().now().nanoseconds / 1_000_000_000

    def set_mode_cb(self, request, response):
        result = self.reducer.set_mode(request.mode)
        if result.effect == Effect.PUBLISH_ZERO:
            self.pub.publish(Twist())
        response.success = result.success
        response.message = result.message
        if result.success:
            self.get_logger().info(result.message)
        else:
            self.get_logger().warn(result.message)
        return response

    def get_mode_cb(self, _request, response):
        response.mode = self.reducer.current_mode()
        return response

    def teleop_cb(self, msg):
        self.last_teleop_msg = msg
        self.apply_effect(self.reducer.on_command(source=Source.TELEOP, now_sec=self.now_sec()))

    def nav2_cb(self, msg):
        self.last_nav2_msg = msg
        self.apply_effect(self.reducer.on_command(source=Source.NAV2, now_sec=self.now_sec()))

    def timer_cb(self):
        self.apply_effect(self.reducer.on_timer(now_sec=self.now_sec()))

    def apply_effect(self, effect: Effect):
        if effect == Effect.FORWARD_TELEOP:
            self.pub.publish(self.last_teleop_msg)
        elif effect == Effect.FORWARD_NAV2:
            self.pub.publish(self.last_nav2_msg)
        elif effect == Effect.PUBLISH_ZERO:
            self.pub.publish(Twist())


def main():
    rclpy.init()
    node = CmdMuxNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()
