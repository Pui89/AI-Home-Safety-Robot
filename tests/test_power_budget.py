import pytest

from pui89_home.power_budget import Load, calculate_power_budget


def test_power_budget_uses_duty_cycle_and_efficiency():
    result = calculate_power_budget(
        [Load("compute", 10, .5), Load("sensors", 4, 1.0)],
        12, 5, .8, .9,
    )
    assert result.average_load_w == pytest.approx(9)
    assert result.nominal_energy_wh == pytest.approx(60)
    assert result.estimated_usable_energy_wh == pytest.approx(43.2)
    assert result.estimated_runtime_hours == pytest.approx(4.8)


def test_power_budget_rejects_zero_load_and_bad_duty():
    with pytest.raises(ValueError):
        calculate_power_budget([Load("off", 0, 0)], 12, 5, .8, .9)
    with pytest.raises(ValueError):
        calculate_power_budget([Load("bad", 4, 1.2)], 12, 5, .8, .9)


def test_power_budget_rejects_boolean_numeric_values():
    with pytest.raises(ValueError):
        calculate_power_budget([Load("bad", True, .5)], 12, 5, .8, .9)
