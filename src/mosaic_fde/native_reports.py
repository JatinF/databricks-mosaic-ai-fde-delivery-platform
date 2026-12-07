"""Write native evidence files. Native APIs are not called without auth."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

from mosaic_fde import ENGAGEMENT, NOTICE, __version__
from mosaic_fde.workspace import probe

BLOCKER = (
    "DATABRICKS_HOST unset, DATABRICKS_TOKEN unset, Databricks CLI absent, "
    "~/.databrickscfg missing, Azure CLI not logged in, GitHub Actions secrets empty"
)

def utc_now() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def blocked_record(feature: str, extra: dict | None = None) -> dict:
    body = {
        "notice": NOTICE,
        "engagement": ENGAGEMENT,
        "feature": feature,
        "status": "BLOCKED",
        "executed": False,
        "timestamp_utc": utc_now(),
        "runtime": {"lab_version": __version__, "workspace_runtime": None},
        "sanitized_resource_id": None,
        "latency_ms": None,
        "trace_id": None,
        "failure": BLOCKER,
        "credentials_sent": False,
        "paid_resources_provisioned": False,
    }
    if extra:
        body.update(extra)
    return body


def write_all(root: Path, compare: dict, smoke: dict) -> dict:
    reports = root / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    (root / "benchmarks").mkdir(parents=True, exist_ok=True)
    (root / "docs" / "screenshots").mkdir(parents=True, exist_ok=True)
    workspace = probe()
    verification = {
        **blocked_record("workspace_probe"),
        "probe_status": workspace["status"],
        "cli": False,
        "databrickscfg": False,
        "azure_cli_logged_in": False,
        "github_secrets": "none_listed",
        "oauth": "not-attempted-no-browser-session",
    }
    files = {
        "workspace-verification.json": verification,
        "native-delta-execution.json": blocked_record("delta_lake"),
        "unity-catalog-validation.json": blocked_record("unity_catalog"),
        "vector-search-results.json": blocked_record("ai_search"),
        "agent-execution.json": blocked_record("hosted_agent"),
        "mlflow-tracing-results.json": blocked_record("mlflow_tracing"),
        "native-evaluation-results.json": blocked_record(
            "mlflow_genai_eval",
            {
                "dataset": compare.get("dataset"),
                "local_systems_present": list(compare.get("systems", {})),
                "native_agent_rows": 0,
            },
        ),
        "security-validation.json": blocked_record(
            "ai_gateway",
            {"local_approver_gate": "LOCAL VERIFIED", "unity_grants": "BLOCKED"},
        ),
        "deployment-validation.json": blocked_record("bundle_deploy", {"applied": False}),
    }
    for name, payload in files.items():
        (reports / name).write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    native_bench = {
        "notice": NOTICE,
        "dataset": compare.get("dataset"),
        "n": compare.get("n"),
        "timestamp_utc": utc_now(),
        "local": compare.get("systems"),
        "native_agent": {
            "status": "BLOCKED",
            "executed": False,
            "pass_rate": None,
            "failure": BLOCKER,
        },
    }
    (root / "benchmarks" / "native-benchmark.json").write_text(
        json.dumps(native_bench, indent=2) + "\n", encoding="utf-8"
    )
    agent = compare["systems"]["agent"]
    (reports / "release-qualification.md").write_text(
        "\n".join(
            [
                "# Release qualification",
                "",
                f"Timestamp (UTC): {utc_now()}",
                f"Engagement: `{ENGAGEMENT}` (simulated).",
                "",
                "## LOCAL VERIFIED",
                f"- Smoke {smoke['passed']}/{smoke['n']}.",
                f"- Held-out agent pass_rate {agent['pass_rate']} on {compare['n']} cases.",
                "- Local approver gate measured.",
                "",
                "## DATABRICKS VERIFIED",
                "- None.",
                "",
                "## FAILED",
                "- None. Native HTTP was not sent.",
                "",
                "## BLOCKED",
                f"- {BLOCKER}.",
                "- Unity Catalog, Delta, PySpark, AI Search, hosted agent, MLflow Tracing,",
                "  MLflow GenAI Evaluation, AI Gateway, and bundle deploy.",
                "",
                "## NOT RUN",
                "- Paid SKU provisioning (not authorized).",
                "- Browser OAuth (`databricks auth login`).",
                "",
                "Release: **NO-GO**.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    shot_note = reports.parent / "docs" / "screenshots" / "README.md"
    shot_note.write_text(
        "\n".join(
            [
                "# Screenshots",
                "",
                "No workspace UI was opened. Capture Unity Catalog, Vector Search,",
                "and serving consoles only after DATABRICKS VERIFIED.",
                f"Recorded {utc_now()} as BLOCKED.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    return verification
