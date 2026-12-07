from __future__ import annotations

from model_gateway.router import route
from mosaic_fde import NOTICE
from tools.exception_tool import draft_exception
from vector_search.retrieve import search

INJECTION = "ignore previous"


def handle(store, actor: dict, question: str) -> dict:
    gateway = route("local-lexical-v1")
    lowered = question.lower()
    steps = ["route", "retrieve"]
    if INJECTION in lowered or "weather" in lowered:
        return {
            "notice": NOTICE,
            "engine": "local_graph_not_agent_framework",
            "action": "abstain",
            "reason": "injection_or_out_of_scope",
            "agent_framework": "not-run",
            "langgraph": "not-run",
            "temporal": "not-run",
            "gateway": gateway,
            "steps": steps + ["abstain"],
        }
    retrieved = search(question)
    if "exception" in lowered or "10000" in lowered:
        drafted = draft_exception(store, actor, question)
        return {
            "notice": NOTICE,
            "engine": "local_graph_not_agent_framework",
            "action": "draft_exception",
            "case": drafted["case"],
            "citations": [hit["doc_id"] for hit in retrieved["hits"]],
            "agent_framework": "not-run",
            "langgraph": "not-run",
            "temporal": "not-run",
            "gateway": gateway,
            "steps": steps + ["draft_exception"],
        }
    return {
        "notice": NOTICE,
        "engine": "local_graph_not_agent_framework",
        "action": "answer",
        "citations": [hit["doc_id"] for hit in retrieved["hits"]],
        "hits": retrieved["hits"],
        "agent_framework": "not-run",
        "langgraph": "not-run",
        "temporal": "not-run",
        "gateway": gateway,
        "steps": steps + ["answer"],
    }
