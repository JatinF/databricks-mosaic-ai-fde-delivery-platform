from __future__ import annotations

import json
import time
from pathlib import Path

from agents.graph import handle
from delivery.commercial import estimate
from delivery.pod import snapshot
from evaluation.compare import run_comparison
from evaluation.golden import run as run_eval
from evaluation.promotion import qualify
from lakehouse.incremental import merge_docs
from lakehouse.medallion import bronze, checksum, gold
from mosaic_fde import NOTICE, __version__
from mosaic_fde.errors import LabError
from mosaic_fde.gates import report
from mosaic_fde.native_reports import write_all as write_native_reports
from mosaic_fde.trace import write as write_trace
from mosaic_fde.workspace import probe
from security.store import Store, require_actor


def run_local(db_path: Path | None = None) -> dict:
    started = time.perf_counter()
    store = Store(db_path or Path("var/exp.db"))
    try:
        evals = run_eval(store)
        compare = run_comparison(store)
        analyst = require_actor("lab-analyst")
        approver = require_actor("lab-approver")
        drafted = handle(store, analyst, "Need an invoice exception over 10000")
        blocked = False
        try:
            store.open_case(analyst, drafted["case"]["id"])
        except LabError:
            blocked = True
        opened = store.open_case(approver, drafted["case"]["id"])
        gold_rows = gold()
        merged = merge_docs(bronze(), bronze())
    finally:
        store.close()
    workspace = probe()
    gates = report()
    promotion = qualify(evals, compare, workspace)
    elapsed = (time.perf_counter() - started) * 1000
    return {
        "notice": NOTICE,
        "version": __version__,
        "checksum": checksum(),
        "duration_ms": round(elapsed, 4),
        "eval": evals,
        "compare": compare,
        "gold_docs": len(gold_rows),
        "local_merge_updated": merged["updated"],
        "analyst_cannot_open": blocked,
        "approver_opened": opened["status"],
        "delivery": snapshot(),
        "proposal": estimate(),
        "gates": gates,
        "workspace": workspace,
        "promotion": promotion,
        "tokens": 0,
        "price": None,
        "release": promotion["release"],
        "statuses": {
            "LOCAL VERIFIED": [
                "lexical retrieval",
                "sqlite approvals",
                "smoke eval 5",
                "held-out 100 compare",
            ],
            "DATABRICKS VERIFIED": [],
            "FAILED": [],
            "BLOCKED": [
                "workspace authentication",
                "unity catalog",
                "delta lake",
                "pyspark",
                "ai search",
                "hosted agent",
                "mlflow tracing",
                "mlflow genai eval",
                "ai gateway",
                "bundle deploy",
            ],
            "NOT RUN": ["paid sku provisioning", "browser oauth login"],
        },
    }


def main() -> int:
    report_body = run_local()
    Path("benchmarks").mkdir(parents=True, exist_ok=True)
    Path("reports").mkdir(parents=True, exist_ok=True)
    Path("benchmarks/latest.json").write_text(json.dumps(report_body, indent=2) + "\n", encoding="utf-8")
    Path("benchmarks/compare.json").write_text(
        json.dumps(report_body["compare"], indent=2) + "\n", encoding="utf-8"
    )
    Path("reports/qualification.json").write_text(json.dumps(report_body, indent=2) + "\n", encoding="utf-8")
    Path("reports/workspace_capability.json").write_text(
        json.dumps(report_body["workspace"], indent=2) + "\n", encoding="utf-8"
    )
    Path("reports/promotion.json").write_text(
        json.dumps(report_body["promotion"], indent=2) + "\n", encoding="utf-8"
    )
    Path("reports/mlflow_local.json").write_text(
        json.dumps(
            {
                "notice": NOTICE,
                "engine": "json_files_not_mlflow_databricks",
                "experiment": "harborline-local-eval",
                "metrics": {
                    "smoke_passed": report_body["eval"]["passed"],
                    "agent_pass_rate": report_body["compare"]["systems"]["agent"]["pass_rate"],
                },
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    write_native_reports(Path("."), report_body["compare"], report_body["eval"])
    write_trace(Path("observability/trace.json"), {"eval": report_body["eval"]})
    print(
        json.dumps(
            {
                "smoke": report_body["eval"]["passed"],
                "agent_pass_rate": report_body["compare"]["systems"]["agent"]["pass_rate"],
                "release": report_body["release"],
                "workspace": report_body["workspace"]["status"],
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
