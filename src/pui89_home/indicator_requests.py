"""Software-only mapping from declared status to configured indicator requests."""
_STATES={"NORMAL","NOTICE","WARNING","FAULT","PRIVACY_ACTIVE","UNKNOWN"}

def resolve_indicator_request(state, configuration, *, audio_muted, hardware_ready):
    """Resolve configured indicator IDs; never drives pins, speakers or LEDs."""
    denied={"physical_output_authority":False}
    if state not in _STATES or not isinstance(audio_muted,bool) or not isinstance(hardware_ready,bool):
        return {"state":"HOLD","reasons":["indicator_state_or_control_invalid"],**denied}
    if hardware_ready is not True:
        return {"state":"HOLD","reasons":["indicator_hardware_not_verified_ready"],**denied}
    if not isinstance(configuration,dict) or set(configuration)!=_STATES:
        return {"state":"HOLD","reasons":["complete_indicator_configuration_required"],**denied}
    entry=configuration.get(state)
    if not isinstance(entry,dict) or set(entry)!={"visual_pattern_id","audio_pattern_id"}:
        return {"state":"HOLD","reasons":["indicator_pattern_schema_invalid"],**denied}
    visual=entry["visual_pattern_id"]; audio=entry["audio_pattern_id"]
    if not isinstance(visual,str) or not visual.strip() or not isinstance(audio,str) or not audio.strip():
        return {"state":"HOLD","reasons":["indicator_pattern_id_missing"],**denied}
    return {"state":"INDICATOR_REQUEST_READY","status_state":state,
            "visual_pattern_id":visual,"audio_pattern_id":None if audio_muted else audio,
            "audio_suppressed":audio_muted,
            "reasons":["configuration_resolved_only_no_physical_output_performed"],**denied}
