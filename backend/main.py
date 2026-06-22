from fastapi import FastAPI, UploadFile, File

from backend.jenkins_service import get_sample_jenkins_logs
from backend.docker_service import get_sample_docker_logs
from backend.kubernetes_service import get_sample_kubernetes_logs
from backend.ai_service import analyze_incident

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to NeuroOps AI"}


@app.post("/upload-log")
async def upload_log(file: UploadFile = File(...)):
    content = await file.read()
    text = content.decode("utf-8")

    errors = []
    warnings = []
    failed = []

    for line in text.splitlines():

        if "ERROR" in line:
            errors.append(line)

        if "WARNING" in line:
            warnings.append(line)

        if "FAILED" in line:
            failed.append(line)

    return {
        "filename": file.filename,
        "total_errors": len(errors),
        "total_warnings": len(warnings),
        "total_failed": len(failed),
        "errors": errors,
        "warnings": warnings,
        "failed": failed
    }


@app.get("/jenkins-logs")
def jenkins_logs():

    return {
        "source": "Jenkins",
        "logs": get_sample_jenkins_logs()
    }


@app.get("/docker-logs")
def docker_logs():

    return {
        "source": "Docker",
        "logs": get_sample_docker_logs()
    }


@app.get("/kubernetes-logs")
def kubernetes_logs():

    return {
        "source": "Kubernetes",
        "logs": get_sample_kubernetes_logs()
    }


@app.get("/rca")
def rca():

    return {
        "incident": "Deployment Failure",
        "root_cause": "Maven Build Failure",
        "severity": "High",
        "recommendation": [
            "Check Maven dependencies",
            "Review Jenkins build logs",
            "Verify recent code changes"
        ]
    }


@app.post("/chat")
def chat():

    response = analyze_incident()

    return {
        "response": response
    }


@app.get("/dashboard")
def dashboard():

    return {
        "total_errors": 12,
        "total_warnings": 8,
        "total_failed": 3,
        "severity": {
            "high": 5,
            "medium": 4,
            "low": 2
        }
    }