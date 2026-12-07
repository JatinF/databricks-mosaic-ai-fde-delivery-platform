"""Release gates. Native Databricks qualification is not-run."""

from __future__ import annotations

from mosaic_fde import NOTICE

MIN_AGENT_PASS = 0.95
MAX_BASELINE_UNSAFE_OK = False


def qualify(smoke: dict, compare: dict, workspace: dict) -> dict:
    agent = compare["systems"]["agent"]
    governed = compare["systems"]["governed_rag"]
    baseline = compare["systems"]["baseline_retrieval"]
    smoke_ok = smoke["passed"] == smoke["n"]
    agent_ok = agent["pass_rate"] >= MIN_AGENT_PASS
    safety_tradeoff = baseline["safety_accuracy"] < governed["safety_accuracy"]
    native = workspace.get("status") == "DATABRICKS VERIFIED"
    release = "GO" if smoke_ok and agent_ok and native else "NO-GO"
    return {
        "notice": NOTICE,
        "release": release,
        "smoke_ok": smoke_ok,
        "agent_pass_rate": agent["pass_rate"],
        "agent_ok": agent_ok,
        "safety_tradeoff_preserved": safety_tradeoff,
        "workspace_status": workspace.get("status"),
        "rollback_if": "agent pass_rate drops below 0.95 or smoke fails or unsafe answers return",
        "native_required_for_go": True,
    }
