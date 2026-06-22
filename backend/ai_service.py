def analyze_incident(log_text):
    if "ERROR" in log_text:
        return "Potential deployment or build failure detected."

    if "WARNING" in log_text:
        return "Potential resource utilization issue detected."

    return "No critical issues detected."