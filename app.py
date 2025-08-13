from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Dict, Any, Optional

from agents.supervisor import run_playbook_for_alert

app = FastAPI(title="Incident Resolution Agent")

class Alert(BaseModel):
    source: str
    severity: str
    service: str
    message: str
    labels: Dict[str, Any] = Field(default_factory=dict)

@app.post("/ingest_alert")
def ingest_alert(alert: Alert):
    """
    Simulates event-driven ingestion. In a real system, Kafka/RabbitMQ would push alerts here.
    """
    result = run_playbook_for_alert(alert.model_dump())
    return {"status": "processed", "result": result}

class PlaybookRequest(BaseModel):
    service: str
    issue: str
    context: Optional[Dict[str, Any]] = None

@app.post("/run_playbook")
def run_playbook(req: PlaybookRequest):
    result = run_playbook_for_alert({
        "source":"manual",
        "severity":"warning",
        "service": req.service,
        "message": req.issue,
        "labels": req.context or {}
    })
    return {"result": result}