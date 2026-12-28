from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parents[1]))
import pytest
from engineering.calculators.rev_x1_preliminary_calcs import (
    RESULT_CLASS, mass_properties, drive_torque_required,
    braking_distance, rectangular_support_tip_threshold,
)

def test_mass_properties_weighted_cog_synthetic():
    r = mass_properties([
        {"mass_kg": 2, "position_mm": [0, 0, 100]},
        {"mass_kg": 1, "position_mm": [30, 0, 200]},
    ])
    assert r["status"] == RESULT_CLASS
    assert r["total_mass_kg"] == pytest.approx(3)
    assert r["cog_mm"] == pytest.approx([10, 0, 400/3])

def test_drive_torque_synthetic_fixture():
    r = drive_torque_required(6, 0, 0, 0.02, 0.04, 2, 0.8)
    assert r["required_tractive_force_N"] == pytest.approx(1.176798)
    assert r["torque_per_driven_wheel_Nm"] == pytest.approx(0.02941995)

def test_braking_distance_includes_latency():
    r = braking_distance(1.0, 0.5, 0.2)
    assert r["latency_distance_m"] == pytest.approx(0.2)
    assert r["braking_distance_m"] == pytest.approx(1.0)
    assert r["total_stopping_distance_m"] == pytest.approx(1.2)

def test_support_polygon_static_margin():
    r = rectangular_support_tip_threshold(100, 120, 20, -30, 150)
    assert r["inside_support_polygon"]
    assert r["minimum_edge_margin_mm"] == pytest.approx(80)
    assert r["ideal_horizontal_acceleration_threshold_m_s2"] == pytest.approx(5.2302133)

def test_rejects_invalid_inputs():
    with pytest.raises(ValueError):
        mass_properties([])
    with pytest.raises(ValueError):
        drive_torque_required(6, 0, 0, 0.02, 0.04, 0)
