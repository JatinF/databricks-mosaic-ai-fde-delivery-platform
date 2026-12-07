from __future__ import annotations

import json
import time
from pathlib import Path

from agents.graph import handle
from delivery.commercial import estimate
from delivery.pod import snapshot
from evaluation.golden import run as run_eval
from lakehouse.medallion import checksum, gold
from mosaic_fde import NOTICE, __version__
from mosaic_fde.errors import LabError
from mosaic_fde.gates import report
from mosaic_fde.trace import write as write_trace
from security.store import Store, require_actor


def run_local(db_path: Path | None = None) -> dict:
    started = time.perf_counter()
    store = Store(db_path or Path("var/exp.db"))
    try:
        evals = run_eval(store)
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
    finally:
        store.close()
    elapsed = (time.perf_counter() - started) * 1000
    return {
        "notice": NOTICE,
        "version": __version__,
        "checksum": checksum(),
        "duration_ms": round(elapsed, 4),
        "eval": evals,
        "gold_docs": len(gold_rows),
        "analyst_cannot_open": blocked,
        "approver_opened": opened["status"],
        "delivery": snapshot(),
        "proposal": estimate(),
        "gates": report(),
        "tokens": 0,
        "price": None,
        "release": "NO-GO",
    }


def main() -> int:
    report_body = run_local()
    path = Path("benchmarks/latest.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report_body, indent=2) + "\n", encoding="utf-8")
    Path("reports").mkdir(parents=True, exist_ok=True)
    Path("reports/qualification.json").write_text(json.dumps(report_body, indent=2) + "\n", encoding="utf-8")
    write_trace(Path("observability/trace.json"), {"eval": report_body["eval"]})
    print(json.dumps({"passed": report_body["eval"]["passed"], "release": report_body["release"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
