"""Local-first runtime readiness gate; does not open network connections."""
_ALLOWED_NETWORK={"DISCONNECTED","CONNECTED","UNKNOWN"}

def evaluate_local_first_runtime(*, local_assets_ready, local_storage_ready,
                                 local_clock_valid, cloud_dependency_required,
                                 remote_feature_requested, network_state):
    """Determine whether core local services can operate without cloud access."""
    denied={"network_connection_authority":False,"cloud_fallback_authority":False}
    flags=(local_assets_ready,local_storage_ready,local_clock_valid,
           cloud_dependency_required,remote_feature_requested)
    if any(not isinstance(v,bool) for v in flags) or network_state not in _ALLOWED_NETWORK:
        return {"state":"HOLD","reasons":["offline_runtime_input_invalid"],**denied}
    if cloud_dependency_required:
        return {"state":"OFFLINE_BLOCKED","reasons":["required_cloud_dependency_declared"],**denied}
    missing=[]
    if not local_assets_ready: missing.append("local_assets_unavailable")
    if not local_storage_ready: missing.append("local_storage_unavailable")
    if not local_clock_valid: missing.append("local_clock_invalid")
    if missing:
        return {"state":"HOLD","reasons":missing,**denied}
    return {"state":"LOCAL_ONLY_READY","network_state":network_state,
            "remote_feature_requested":remote_feature_requested,
            "remote_feature_available":False,
            "reasons":["core_readiness_is_local_only","remote_features_never_required_for_core"],
            **denied}
