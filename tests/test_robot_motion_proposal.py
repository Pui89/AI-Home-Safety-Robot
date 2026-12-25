"""Standard-library contract tests for the AI HOME Rev B motion proposal."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pui89_home.robot import DriveInterlocks, MotionStatus, propose_motion


READY = DriveInterlocks(
    supervised_mode=True,
    physical_estop_chain_healthy_signal=True,
    bumper_clear=True,
    obstacle_clear=True,
    localization_valid=True,
    watchdog_fresh=True,
    battery_state_acceptable=True,
    motor_driver_ready_signal=True,
)


class MotionProposalTests(unittest.TestCase):
    def test_default_interlocks_hold(self):
        result = propose_motion(0.05, 0.05, DriveInterlocks(), 0.1)
        self.assertEqual(result.status, MotionStatus.EMERGENCY_STOP)
        self.assertEqual((result.left_wheel_mps, result.right_wheel_mps), (0.0, 0.0))

    def test_estop_unhealthy_has_priority(self):
        result = propose_motion(0.05, 0.05, READY.__class__(**{**READY.__dict__, "physical_estop_chain_healthy_signal": False}), 0.1)
        self.assertEqual(result.status, MotionStatus.EMERGENCY_STOP)

    def test_each_interlock_failure_holds(self):
        for key in ("supervised_mode", "bumper_clear", "obstacle_clear",
                    "localization_valid", "watchdog_fresh",
                    "battery_state_acceptable", "motor_driver_ready_signal"):
            with self.subTest(interlock=key):
                state = READY.__class__(**{**READY.__dict__, key: False})
                result = propose_motion(0.05, 0.05, state, 0.1)
                self.assertEqual(result.status, MotionStatus.HOLD)
                self.assertEqual((result.left_wheel_mps, result.right_wheel_mps), (0.0, 0.0))

    def test_speed_limit_must_be_explicit(self):
        result = propose_motion(0.01, 0.01, READY)
        self.assertEqual(result.status, MotionStatus.HOLD)

    def test_speed_limit_is_enforced(self):
        result = propose_motion(0.2, 0.0, READY, 0.1)
        self.assertEqual(result.status, MotionStatus.REJECTED)

    def test_valid_request_returns_proposal_not_actuation(self):
        result = propose_motion(0.05, -0.05, READY, 0.1)
        self.assertEqual(result.status, MotionStatus.PROPOSAL_READY)
        self.assertEqual(result.reasons, ("simulation_proposal_only_no_actuation",))

    def test_boolean_speed_values_are_rejected(self):
        result = propose_motion(True, 0.0, READY, 0.1)
        self.assertEqual(result.status, MotionStatus.REJECTED)

    def test_non_boolean_interlock_signal_holds(self):
        state = READY.__class__(**{**READY.__dict__, "obstacle_clear": "yes"})
        result = propose_motion(0.05, 0.05, state, 0.1)
        self.assertEqual(result.status, MotionStatus.HOLD)

    def test_nan_and_infinity_are_rejected(self):
        for value in (float("nan"), float("inf"), -float("inf")):
            with self.subTest(value=value):
                result = propose_motion(value, 0.0, READY, 0.1)
                self.assertEqual(result.status, MotionStatus.REJECTED)


if __name__ == "__main__":
    unittest.main()
