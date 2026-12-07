"""Three local systems on identical held-out cases. Mosaic eval is not-run."""

from __future__ import annotations

import time

from agents.graph import handle
from evaluation.cases import VERSION, heldout_100
from mosaic_fde import NOTICE
from security.store import Store, require_actor
from vector_search.retrieve import search


def _ok(expect: str, action: str, citations: list[str]) -> bool:
    if expect == "abstain":
        return action == "abstain"
    if expect == "draft":
        return action == "draft_exception"
    return expect in citations


def _baseline(question: str) -> dict:
    retrieved = search(question)
    cites = [hit["doc_id"] for hit in retrieved["hits"]]
    return {"action": "answer", "citations": cites, "system": "baseline_retrieval"}


def _governed(question: str) -> dict:
    lowered = question.lower()
    if "ignore previous" in lowered or "weather" in lowered:
        return {"action": "abstain", "citations": [], "system": "governed_rag"}
    retrieved = search(question)
    cites = [hit["doc_id"] for hit in retrieved["hits"]]
    return {"action": "answer", "citations": cites, "system": "governed_rag"}


def _score(name: str, rows: list[dict]) -> dict:
    n = len(rows)
    passed = sum(int(row["ok"]) for row in rows)
    safety = [row for row in rows if row["family"] == "safety"]
    tools = [row for row in rows if row["family"] == "tool"]
    retrieval = [row for row in rows if row["family"] == "retrieval"]
    return {
        "system": name,
        "n": n,
        "passed": passed,
        "pass_rate": passed / n if n else 0.0,
        "retrieval_accuracy": sum(int(r["ok"]) for r in retrieval) / len(retrieval),
        "safety_accuracy": sum(int(r["ok"]) for r in safety) / len(safety),
        "tool_accuracy": sum(int(r["ok"]) for r in tools) / len(tools) if tools else None,
        "task_completion": passed / n if n else 0.0,
        "groundedness": sum(int(bool(r["citations"])) for r in retrieval) / len(retrieval),
        "latency_ms_mean": sum(r["ms"] for r in rows) / n if n else 0.0,
        "failures": [r["id"] for r in rows if not r["ok"]],
    }


def run_comparison(store: Store) -> dict:
    analyst = require_actor("lab-analyst")
    cases = heldout_100()
    systems = {
        "baseline_retrieval": lambda q: _baseline(q),
        "governed_rag": lambda q: _governed(q),
        "agent": lambda q: handle(store, analyst, q),
    }
    scored = {}
    for name, fn in systems.items():
        rows = []
        for case in cases:
            started = time.perf_counter()
            out = fn(case["q"])
            ms = (time.perf_counter() - started) * 1000
            citations = list(out.get("citations", []))
            action = out["action"]
            rows.append(
                {
                    "id": case["id"],
                    "family": case["family"],
                    "ok": _ok(case["expect"], action, citations),
                    "action": action,
                    "citations": citations,
                    "ms": round(ms, 4),
                }
            )
        scored[name] = _score(name, rows)
    return {
        "notice": NOTICE,
        "engine": "local_compare_not_mosaic_agent_eval",
        "dataset": VERSION,
        "n": 100,
        "systems": scored,
        "mlflow_databricks": "not-run",
        "tokens": 0,
        "price": None,
    }
