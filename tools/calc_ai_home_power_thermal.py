#!/usr/bin/env python3
"""Deterministic AI HOME power/runtime/thermal calculator; no guessed defaults."""
from __future__ import annotations
import json, math, sys
from pathlib import Path

def _number(value, name, minimum=None, maximum=None):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite numeric value")
    if minimum is not None and value < minimum:
        raise ValueError(f"{name} must be >= {minimum}")
    if maximum is not None and value > maximum:
        raise ValueError(f"{name} must be <= {maximum}")
    return float(value)

def calculate(data):
    b=data["battery"]
    v=_number(b["nominal_voltage_v"],"battery.nominal_voltage_v",0.01)
    ah=_number(b["capacity_ah"],"battery.capacity_ah",0.01)
    usable=_number(b["usable_energy_fraction"],"battery.usable_energy_fraction",0.01,1.0)
    eff=_number(b["discharge_efficiency"],"battery.discharge_efficiency",0.01,1.0)
    max_w=_number(b["maximum_continuous_power_w"],"battery.maximum_continuous_power_w",0.01)
    avg_w=peak_w=thermal_w=0.0
    for load in data["loads"]:
        name=load["load_id"]
        avg=_number(load["average_power_w"],f"{name}.average_power_w",0)
        peak=_number(load["peak_power_w"],f"{name}.peak_power_w",0)
        duty=_number(load["duty_cycle"],f"{name}.duty_cycle",0,1)
        heat=_number(load["thermal_dissipation_w"],f"{name}.thermal_dissipation_w",0)
        if peak < avg:
            raise ValueError(f"{name}.peak_power_w must be >= average_power_w")
        avg_w += avg*duty
        peak_w += peak
        thermal_w += heat
    runtime=(v*ah*usable*eff)/avg_w if avg_w>0 else None
    if runtime is None:
        raise ValueError("aggregate average load must be greater than zero")
    margin=(max_w-peak_w)/max_w
    t=data["thermal"]
    ambient=_number(t["ambient_max_c"],"thermal.ambient_max_c")
    rth=_number(t["compute_thermal_resistance_c_per_w"],"thermal.compute_thermal_resistance_c_per_w",0)
    compute_heat=_number(t["compute_dissipation_w"],"thermal.compute_dissipation_w",0)
    tmax=_number(t["maximum_junction_temperature_c"],"thermal.maximum_junction_temperature_c")
    predicted=ambient+compute_heat*rth
    return {
      "status":"CALCULATED_NOT_VALIDATED",
      "battery_energy_nominal_wh":v*ah,
      "average_load_w":avg_w,
      "aggregate_peak_load_w":peak_w,
      "runtime_estimate_hours":runtime,
      "continuous_power_margin_fraction":margin,
      "total_declared_thermal_dissipation_w":thermal_w,
      "compute_junction_estimate_c":predicted,
      "compute_thermal_margin_c":tmax-predicted,
      "limitations":["Input values are user/vendor/measurement supplied; calculator does not verify them.","No motor acceleration, stall, ageing, temperature derating, wiring loss or transient waveform is inferred.","Thermal estimate is a one-node steady-state approximation, not CFD or enclosure validation.","No result is evidence of a physical robot test or safety approval."]
    }

def main(path):
    data=json.loads(Path(path).read_text(encoding="utf-8"))
    print(json.dumps(calculate(data),indent=2))

if __name__=="__main__":
    if len(sys.argv)!=2:
        raise SystemExit("Usage: python tools/calc_ai_home_power_thermal.py config.json")
    main(sys.argv[1])
