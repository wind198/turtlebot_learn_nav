import rclpy
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient
from rclpy.node import Node
from tb3_om_interfaces.srv import CancelMission, CreateMission, MissionStatus


class MissionManager(Node):
    def __init__(self):
        super().__init__("tb3_om_mission_manager")
        self.client = ActionClient(self, NavigateToPose, "navigate_to_pose")
        self.goal_handle = None
        self.state = "IDLE"
        self.message = "ready"
        self.create_service(CreateMission, "/mission/create", self.create_cb)
        self.create_service(CancelMission, "/mission/cancel", self.cancel_cb)
        self.create_service(MissionStatus, "/mission/status", self.status_cb)

    def create_cb(self, request, response):
        if not self.client.wait_for_server(timeout_sec=2.0):
            response.accepted = False
            response.message = "Nav2 NavigateToPose action server unavailable"
            return response

        goal = NavigateToPose.Goal()
        goal.pose = request.goal
        future = self.client.send_goal_async(goal, feedback_callback=self.feedback_cb)
        future.add_done_callback(self.goal_response_cb)
        self.state = "SENT"
        self.message = "goal sent"
        response.accepted = True
        response.message = self.message
        return response

    def cancel_cb(self, _request, response):
        if self.goal_handle is None:
            response.success = True
            response.message = "no active mission"
            self.state = "IDLE"
            self.message = response.message
            return response
        self.goal_handle.cancel_goal_async()
        self.state = "CANCELING"
        self.message = "cancel requested"
        response.success = True
        response.message = self.message
        return response

    def status_cb(self, _request, response):
        response.state = self.state
        response.message = self.message
        return response

    def goal_response_cb(self, future):
        self.goal_handle = future.result()
        if not self.goal_handle.accepted:
            self.state = "REJECTED"
            self.message = "goal rejected"
            self.goal_handle = None
            return
        self.state = "ACTIVE"
        self.message = "goal accepted"
        self.goal_handle.get_result_async().add_done_callback(self.result_cb)

    def feedback_cb(self, _feedback):
        if self.state == "ACTIVE":
            self.message = "navigating"

    def result_cb(self, future):
        status = future.result().status
        self.state = "SUCCEEDED" if status == 4 else f"DONE_STATUS_{status}"
        self.message = "mission finished"
        self.goal_handle = None


def main():
    rclpy.init()
    node = MissionManager()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
