from __future__ import annotations

from mosaic_fde import ENGAGEMENT, NOTICE

MILESTONES = (
    {"id": "M1", "name": "Discovery complete", "status": "done"},
    {"id": "M2", "name": "Local RAG and eval", "status": "done"},
    {"id": "M3", "name": "Mosaic Vector Search", "status": "blocked_not_run"},
    {"id": "M4", "name": "Workspace serving", "status": "blocked_not_run"},
    {"id": "M5", "name": "Handover", "status": "planned"},
)

RISKS = (
    {"id": "R1", "item": "No Databricks workspace token", "severity": "high"},
    {"id": "R2", "item": "Simulated SOW treated as a real engagement", "severity": "high"},
)

ADRS = ({"id": "ADR-0001", "title": "Local stand-in until a workspace exists", "status": "accepted"},)


def snapshot() -> dict:
    return {
        "notice": NOTICE,
        "engagement": ENGAGEMENT,
        "pod": {
            "lead": "simulated-fde-lead",
            "capacity_hours": 40,
            "allocated_hours": 18,
            "rag": "simulated_not_deloitte_staffing",
        },
        "milestones": list(MILESTONES),
        "risks": list(RISKS),
        "adrs": list(ADRS),
        "readiness": "NO-GO",
    }
