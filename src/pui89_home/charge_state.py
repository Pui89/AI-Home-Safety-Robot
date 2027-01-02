"""Report-only charge state derived from supplied power telemetry."""
from __future__ import annotations
from pui89_home.power_telemetry_guard import PowerAssessment, PowerReadings

def summarize_charge_state(readings, assessment):
    denied={"charge_enable_authority":False,"power_enable_authority":False}
    if not isinstance(readings,PowerReadings) or not isinstance(assessment,PowerAssessment):
        return {"state":"HOLD","reasons":["invalid_power_telemetry_or_assessment"],**denied}
    if assessment.state=="HOLD" or assessment.state=="FAULT_HOLD":
        return {"state":"FAULT_HOLD","reasons":list(assessment.reasons),**denied}
    if assessment.state=="SIMULATION_ONLY":
        return {"state":"SIMULATION_ONLY","reasons":["synthetic_telemetry_is_not_product_state"],**denied}
    if assessment.state!="WITHIN_LIMITS_NOT_SAFETY_CERTIFIED":
        return {"state":"HOLD","reasons":["power_assessment_not_reviewable"],**denied}
    if not readings.charger_connected:
        state="NOT_CHARGING_REPORTED"
    elif readings.charge_current_a>0:
        state="CHARGING_REPORTED_NOT_VERIFIED"
    elif readings.charge_current_a==0:
        state="CHARGER_CONNECTED_NOT_CHARGING"
    else:
        return {"state":"HOLD","reasons":["charge_current_sign_invalid"],**denied}
    return {"state":state,"reasons":["supplied_telemetry_projection_only_not_hardware_readback"],
            "charge_enable_authority":False,"power_enable_authority":False}
