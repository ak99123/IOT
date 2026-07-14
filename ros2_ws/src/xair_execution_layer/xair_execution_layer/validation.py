def should_execute(age_ms: float, validity_window_ms: float) -> bool:
    return age_ms <= validity_window_ms

def classify_action(age_ms: float, validity_window_ms: float) -> str:
    return "EXECUTE" if should_execute(age_ms, validity_window_ms) else "REVOKE"
