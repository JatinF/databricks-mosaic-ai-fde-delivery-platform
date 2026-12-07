"""Simulated FDE pod. Not Deloitte staffing and not named people."""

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
    {"id": "R3", "item": "Free Edition quotas unknown until login", "severity": "medium"},
)

ADRS = (
    {"id": "ADR-0001", "title": "Local stand-in until a workspace exists", "status": "accepted"},
    {"id": "ADR-0002", "title": "Refuse to send env tokens from the lab process", "status": "accepted"},
)


def snapshot() -> dict:
    return {
        "notice": NOTICE,
        "engagement": ENGAGEMENT,
        "kind": "simulated_pod_not_deloitte_staffing",
        "operating_model": {
            "onshore_hours": 24,
            "offshore_hours": 16,
            "overlap_hours": 2,
            "label": "simulated_onshore_offshore",
        },
        "pod": {
            "lead": "simulated-fde-lead",
            "engineers": 3,
            "roles": ["lead", "platform", "eval"],
            "capacity_hours": 40,
            "allocated_hours": 18,
            "forecast_next_sprint_hours": 32,
            "rag": "simulated_not_deloitte_staffing",
        },
        "escalation": {
            "sev1": "simulated-fde-lead",
            "workspace_blocker": "sponsor gate; do not invent credentials",
        },
        "acceptance": [
            "smoke 5/5",
            "held-out agent pass_rate >= 0.95",
            "workspace probe DATABRICKS VERIFIED",
        ],
        "readiness_review": "NO-GO until Databricks verified",
        "milestones": list(MILESTONES),
        "risks": list(RISKS),
        "adrs": list(ADRS),
        "readiness": "NO-GO",
    }
