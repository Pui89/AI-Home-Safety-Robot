import math
import pytest

from pui89_home.mechanical_sizing import estimate_static_stability, estimate_wheel_torque_nm


def test_stability_reports_positive_margins_for_central_cg():
    result = estimate_static_stability(0.22, 0.26, 0.12, 0.0, 0.0)
    assert result.stable_projection
    assert result.lateral_margin_m == pytest.approx(0.11)
    assert result.longitudinal_margin_m == pytest.approx(0.13)
    assert 0 < result.lateral_tip_angle_deg < 90


def test_stability_rejects_cg_outside_support_polygon():
    result = estimate_static_stability(0.22, 0.26, 0.12, 0.12, 0.0)
    assert not result.stable_projection
    assert result.lateral_margin_m < 0


def test_torque_estimate_is_positive_and_scales_with_mass():
    one = estimate_wheel_torque_nm(5, 0.04, 2, 0, 0.02, 0.1, 0.8)
    two = estimate_wheel_torque_nm(10, 0.04, 2, 0, 0.02, 0.1, 0.8)
    assert one > 0
    assert two == pytest.approx(2 * one)


@pytest.mark.parametrize("kwargs", [
    {"total_mass_kg": True, "wheel_radius_m": .04, "driven_wheel_count": 2, "grade_angle_deg": 0, "rolling_resistance_coefficient": .02, "target_acceleration_mps2": .1, "drivetrain_efficiency": .8},
    {"total_mass_kg": 5, "wheel_radius_m": .04, "driven_wheel_count": 0, "grade_angle_deg": 0, "rolling_resistance_coefficient": .02, "target_acceleration_mps2": .1, "drivetrain_efficiency": .8},
])
def test_torque_rejects_invalid_inputs(kwargs):
    with pytest.raises(ValueError):
        estimate_wheel_torque_nm(**kwargs)
