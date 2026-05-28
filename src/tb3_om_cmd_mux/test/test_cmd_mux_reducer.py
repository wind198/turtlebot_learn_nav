import unittest

from tb3_om_cmd_mux.application.cmd_mux_reducer import CmdMuxReducer, Effect
from tb3_om_cmd_mux.domain.modes import Source


class TestCmdMuxReducer(unittest.TestCase):
    def test_manual_forwards_only_teleop(self):
        reducer = CmdMuxReducer(default_mode="MANUAL", command_timeout_sec=0.5)

        self.assertEqual(reducer.on_command(source=Source.TELEOP, now_sec=1.0), Effect.FORWARD_TELEOP)
        self.assertEqual(reducer.on_command(source=Source.NAV2, now_sec=1.1), Effect.NONE)

    def test_adas_forwards_only_nav2(self):
        reducer = CmdMuxReducer(default_mode="MANUAL", command_timeout_sec=0.5)
        self.assertTrue(reducer.set_mode("ADAS").success)

        self.assertEqual(reducer.on_command(source=Source.TELEOP, now_sec=1.0), Effect.NONE)
        self.assertEqual(reducer.on_command(source=Source.NAV2, now_sec=1.1), Effect.FORWARD_NAV2)

    def test_estop_publishes_zero_and_rejects_sources(self):
        reducer = CmdMuxReducer(default_mode="MANUAL", command_timeout_sec=0.5)
        result = reducer.set_mode("E_STOP")

        self.assertTrue(result.success)
        self.assertEqual(result.effect, Effect.PUBLISH_ZERO)
        self.assertEqual(reducer.on_command(source=Source.TELEOP, now_sec=1.0), Effect.PUBLISH_ZERO)
        self.assertEqual(reducer.on_command(source=Source.NAV2, now_sec=1.0), Effect.PUBLISH_ZERO)

    def test_stale_active_source_publishes_zero_once(self):
        reducer = CmdMuxReducer(default_mode="MANUAL", command_timeout_sec=0.5)
        self.assertEqual(reducer.on_command(source=Source.TELEOP, now_sec=1.0), Effect.FORWARD_TELEOP)

        self.assertEqual(reducer.on_timer(now_sec=1.2), Effect.NONE)
        self.assertEqual(reducer.on_timer(now_sec=1.6), Effect.PUBLISH_ZERO)
        self.assertEqual(reducer.on_timer(now_sec=1.7), Effect.NONE)

    def test_invalid_mode_rejected(self):
        reducer = CmdMuxReducer(default_mode="MANUAL", command_timeout_sec=0.5)
        result = reducer.set_mode("AUTO")

        self.assertFalse(result.success)
        self.assertEqual(reducer.current_mode(), "MANUAL")


if __name__ == "__main__":
    unittest.main()
