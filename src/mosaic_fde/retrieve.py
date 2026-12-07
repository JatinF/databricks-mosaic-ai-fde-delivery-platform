"""Lexical retrieval. Mosaic AI Vector Search is not-run."""

from __future__ import annotations

from mosaic_fde import NOTICE
from mosaic_fde.corpus import chunks


def search(query: str, k: int = 3) -> dict:
    q = set(query.lower().split())
    scored = []
    for chunk in chunks():
        tokens = (
            set(chunk["text"].lower().split())
            | set(chunk["title"].lower().split())
            | {chunk["doc_id"].lower()}
        )
        score = len(q & tokens)
        scored.append((score, chunk))
    scored.sort(key=lambda item: (-item[0], item[1]["doc_id"]))
    hits = [chunk for score, chunk in scored[:k] if score > 0]
    return {
        "notice": NOTICE,
        "engine": "lexical_not_mosaic_vector_search",
        "mosaic_vector_search": "not-run",
        "hits": hits,
    }
