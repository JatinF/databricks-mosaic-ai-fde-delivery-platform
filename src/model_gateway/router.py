from __future__ import annotations

from mosaic_fde import NOTICE

ALLOWED = frozenset({"local-lexical-v1"})


def route(model_id: str) -> dict:
    allowed = model_id in ALLOWED
    return {
        "notice": NOTICE,
        "engine": "local_router_not_ai_gateway",
        "ai_gateway": "not-run",
        "model_serving": "not-run",
        "model_id": model_id,
        "allowed": allowed,
    }
