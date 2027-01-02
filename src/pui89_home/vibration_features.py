"""Feature extraction for supplied calibrated vibration sample windows.

Derived RMS, crest-factor and kurtosis calculations are range-checked; numeric
overflow returns HOLD rather than emitting non-finite diagnostic features.
"""
import math

def _finite_number(value):
    if isinstance(value,bool) or not isinstance(value,(int,float)): return False
    try: return math.isfinite(float(value))
    except (OverflowError,TypeError,ValueError): return False

def extract_vibration_features(samples, *, sample_rate_hz, calibration_state, evidence_ref):
    denied={"fault_diagnosis_authority":False,"actuation_authority":False}
    if calibration_state!="CURRENT":
        return {"state":"HOLD","reasons":["vibration_sensor_calibration_not_current"],**denied}
    if not isinstance(evidence_ref,str) or not evidence_ref.strip():
        return {"state":"HOLD","reasons":["sample_window_evidence_missing"],**denied}
    if not _finite_number(sample_rate_hz) or sample_rate_hz<=0:
        return {"state":"HOLD","reasons":["sample_rate_invalid"],**denied}
    if not isinstance(samples,(list,tuple)) or len(samples)<8:
        return {"state":"HOLD","reasons":["insufficient_samples"],**denied}
    if any(not _finite_number(v) for v in samples):
        return {"state":"HOLD","reasons":["sample_invalid_or_nonfinite"],**denied}
    try:
        mean=math.fsum(float(v) for v in samples)/len(samples)
        ac=[float(v)-mean for v in samples]
        square_terms=[v*v for v in ac]
        rms=math.sqrt(math.fsum(square_terms)/len(ac))
        peak=max(abs(v) for v in ac)
        if rms==0:
            crest=0.0
            kurtosis=0.0
        else:
            crest=peak/rms
            fourth_terms=[v**4 for v in ac]
            m4=math.fsum(fourth_terms)/len(ac)
            kurtosis=m4/(rms**4)-3.0
    except (OverflowError, ValueError, ZeroDivisionError):
        return {"state":"HOLD","reasons":["vibration_feature_computation_out_of_numeric_range"],**denied}
    derived=[mean,rms,peak,crest,kurtosis,*ac,*square_terms]
    if "fourth_terms" in locals(): derived.extend(fourth_terms)
    if not all(math.isfinite(v) for v in derived):
        return {"state":"HOLD","reasons":["vibration_feature_computation_out_of_numeric_range"],**denied}
    return {"state":"FEATURES_EXTRACTED_NOT_DIAGNOSIS","sample_count":len(ac),
            "sample_rate_hz":float(sample_rate_hz),"mean":mean,
            "features":{"rms_ac":rms,"peak_abs_ac":peak,"crest_factor":crest,"kurtosis":kurtosis},
            "evidence_ref":evidence_ref,
            "reasons":["caller_supplied_calibrated_samples_only_no_sensor_accuracy_claim"],
            **denied}
