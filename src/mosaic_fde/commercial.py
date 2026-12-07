"""Simulated proposal numbers. Not a signed SOW."""

from __future__ import annotations

from mosaic_fde import ENGAGEMENT, NOTICE


def estimate() -> dict:
    return {
        "notice": NOTICE,
        "engagement": ENGAGEMENT,
        "kind": "simulated_proposal_not_a_contract",
        "phases": [
            {"name": "Discovery", "hours": 40, "usd": 0},
            {"name": "Local POC", "hours": 80, "usd": 0},
            {"name": "Workspace Mosaic", "hours": 120, "usd": 0, "status": "not-run"},
        ],
        "total_hours": 240,
        "currency": "USD",
        "price": None,
    }
