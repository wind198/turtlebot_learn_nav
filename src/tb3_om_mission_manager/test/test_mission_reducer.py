import unittest

from tb3_om_mission_manager.application.mission_reducer import Effect, MissionReducer
from tb3_om_mission_manager.domain.goal_validation import validate_goal_fields
from tb3_om_mission_manager.domain.mission_state import MissionState


class TestMissionReducer(unittest.TestCase):
    def test_create_mission_enters_pending_and_requests_nav2_goal(self):
        reducer = MissionReducer()
        decision = reducer.create_requested(mission_id="m1")

        self.assertTrue(decision.accepted)
        self.assertEqual(decision.effect, Effect.SEND_NAV2_GOAL)
        self.assertEqual(reducer.status().state, MissionState.PENDING)

    def test_reject_new_mission_while_active_by_default(self):
        reducer = MissionReducer()
        reducer.create_requested(mission_id="m1")
        reducer.nav2_goal_accepted()

        decision = reducer.create_requested(mission_id="m2")

        self.assertFalse(decision.accepted)
        self.assertEqual(reducer.status().mission_id, "m1")

    def test_cancel_active_mission_requests_nav2_cancel(self):
        reducer = MissionReducer()
        reducer.create_requested(mission_id="m1")
        reducer.nav2_goal_accepted()

        decision = reducer.cancel_requested()

        self.assertTrue(decision.accepted)
        self.assertEqual(decision.effect, Effect.CANCEL_NAV2_GOAL)
        self.assertEqual(reducer.status().state, MissionState.CANCELING)

    def test_result_mapping(self):
        reducer = MissionReducer()
        reducer.create_requested(mission_id="m1")
        reducer.nav2_goal_accepted()

        reducer.result_received(succeeded=True)
        self.assertEqual(reducer.status().state, MissionState.SUCCEEDED)

        reducer.create_requested(mission_id="m2")
        reducer.result_received(succeeded=False, canceled=True)
        self.assertEqual(reducer.status().state, MissionState.CANCELED)

    def test_goal_validation_rejects_bad_values(self):
        self.assertFalse(validate_goal_fields(frame_id="", x=0, y=0, z=0, qx=0, qy=0, qz=0, qw=1)[0])
        self.assertFalse(validate_goal_fields(frame_id="map", x=float("nan"), y=0, z=0, qx=0, qy=0, qz=0, qw=1)[0])
        self.assertFalse(validate_goal_fields(frame_id="map", x=0, y=0, z=0, qx=0, qy=0, qz=0, qw=0)[0])
        self.assertTrue(validate_goal_fields(frame_id="map", x=0, y=0, z=0, qx=0, qy=0, qz=0, qw=1)[0])


if __name__ == "__main__":
    unittest.main()
