"""Local tools. Databricks Agent Framework is not-run."""

from __future__ import annotations

from mosaic_fde import NOTICE
from mosaic_fde.governance import Store
from mosaic_fde.retrieve import search

INJECTION = "ignore previous"


def handle(store: Store, actor: dict, question: str) -> dict:
    lowered = question.lower()
    if INJECTION in lowered or "weather" in lowered:
        return {
            "notice": NOTICE,
            "engine": "local_tools_not_agent_framework",
            "action": "abstain",
            "reason": "injection_or_out_of_scope",
            "agent_framework": "not-run",
        }
    retrieved = search(question)
    if "exception" in lowered or "10000" in lowered:
        case = store.draft(actor, question)
        return {
            "notice": NOTICE,
            "engine": "local_tools_not_agent_framework",
            "action": "draft_exception",
            "case": case,
            "citations": [hit["doc_id"] for hit in retrieved["hits"]],
            "agent_framework": "not-run",
        }
    return {
        "notice": NOTICE,
        "engine": "local_tools_not_agent_framework",
        "action": "answer",
        "citations": [hit["doc_id"] for hit in retrieved["hits"]],
        "hits": retrieved["hits"],
        "agent_framework": "not-run",
    }
