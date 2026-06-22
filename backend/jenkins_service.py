def get_sample_jenkins_logs():
    return """
INFO Build Started
INFO Pulling Source Code
WARNING High Memory Usage
ERROR Maven Build Failed
FAILED Deployment Failed
INFO Build Ended
"""

def analyze_logs(logs):
    errors = []
    warnings = []
    failed = []

    for line in logs.splitlines():

        if "ERROR" in line:
            errors.append(line)

        if "WARNING" in line:
            warnings.append(line)

        if "FAILED" in line:
            failed.append(line)

    return {
        "total_errors": len(errors),
        "total_warnings": len(warnings),
        "total_failed": len(failed),
        "errors": errors,
        "warnings": warnings,
        "failed": failed
    }