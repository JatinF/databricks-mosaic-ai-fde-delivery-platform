from __future__ import annotations

from mosaic_fde import NOTICE
from security.store import Store


def draft_exception(store: Store, actor: dict, note: str) -> dict:
    case = store.draft(actor, note)
    return {
        "notice": NOTICE,
        "tool": "draft_exception",
        "langgraph": "not-run",
        "temporal": "not-run",
        "case": case,
    }
