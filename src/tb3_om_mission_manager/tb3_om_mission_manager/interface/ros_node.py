import uuid

import rclpy
from action_msgs.msg import GoalStatus
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient
from rclpy.node import Node
from tb3_om_interfaces.srv import CancelMission, CreateMission, MissionStatus, SetMode

from tb3_om_mission_manager.application.mission_reducer import Effect, MissionReducer
from tb3_om_mission_manager.domain.goal_validation import validate_goal_fields


class MissionManagerNode(Node):
    def __init__(self):
        super().__init__("tb3_om_mission_manager")
        action_name = self.declare_parameter("nav2_action_name", "navigate_to_pose").value
        self.server_wait_timeout_sec = self.declare_parameter(
            "nav2_server_wait_timeout_sec",
            2.0,
        ).value
        self.allow_replace_active = self.declare_parameter("allow_replace_active", False).value

        self.reducer = MissionReducer(allow_replace_active=self.allow_replace_active)
        self.client = ActionClient(self, NavigateToPose, action_name)
        self.mode_client = self.create_client(SetMode, "/cmd_mux/set_mode")
        self.goal_handle = None
        self.pending_goal = None

        self.create_service(CreateMission, "/mission/create", self.create_cb)
        self.create_service(CancelMission, "/mission/cancel", self.cancel_cb)
        self.create_service(MissionStatus, "/mission/status", self.status_cb)

    def create_cb(self, request, response):
        valid, message = self.validate_goal(request.goal)
        if not valid:
            response.accepted = False
            response.message = message
            return response

        mission_id = str(uuid.uuid4())
        decision = self.reducer.create_requested(mission_id=mission_id)
        if not decision.accepted:
            response.accepted = False
            response.message = decision.message
            return response

        if not self.client.wait_for_server(timeout_sec=self.server_wait_timeout_sec):
            self.reducer.nav2_unavailable()
            response.accepted = False
            response.message = self.reducer.status().message
            return response

        goal = NavigateToPose.Goal()
        goal.pose = request.goal
        self.pending_goal = goal
        future = self.client.send_goal_async(goal, feedback_callback=self.feedback_cb)
        future.add_done_callback(self.goal_response_cb)
        response.accepted = True
        response.message = f"mission_id={mission_id}"
        return response

    def cancel_cb(self, _request, response):
        decision = self.reducer.cancel_requested()
        if decision.effect == Effect.CANCEL_NAV2_GOAL and self.goal_handle is not None:
            self.goal_handle.cancel_goal_async()
        response.success = decision.accepted
        response.message = decision.message
        return response

    def status_cb(self, _request, response):
        snapshot = self.reducer.status()
        response.state = snapshot.state.value
        response.message = snapshot.message if not snapshot.mission_id else f"{snapshot.message}; mission_id={snapshot.mission_id}"
        return response

    def goal_response_cb(self, future):
        self.goal_handle = future.result()
        if not self.goal_handle.accepted:
            self.reducer.nav2_goal_rejected()
            self.goal_handle = None
            return
        effect = self.reducer.nav2_goal_accepted()
        if effect == Effect.SET_ADAS_MODE:
            self.set_adas_mode()
        self.goal_handle.get_result_async().add_done_callback(self.result_cb)

    def feedback_cb(self, _feedback):
        self.reducer.feedback_received()

    def result_cb(self, future):
        status = future.result().status
        self.reducer.result_received(
            succeeded=status == GoalStatus.STATUS_SUCCEEDED,
            canceled=status == GoalStatus.STATUS_CANCELED,
        )
        self.goal_handle = None

    def set_adas_mode(self):
        if not self.mode_client.service_is_ready():
            self.mode_client.wait_for_service(timeout_sec=0.2)
        if self.mode_client.service_is_ready():
            request = SetMode.Request()
            request.mode = "ADAS"
            self.mode_client.call_async(request)

    @staticmethod
    def validate_goal(goal):
        return validate_goal_fields(
            frame_id=goal.header.frame_id,
            x=goal.pose.position.x,
            y=goal.pose.position.y,
            z=goal.pose.position.z,
            qx=goal.pose.orientation.x,
            qy=goal.pose.orientation.y,
            qz=goal.pose.orientation.z,
            qw=goal.pose.orientation.w,
        )


def main():
    rclpy.init()
    node = MissionManagerNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()
