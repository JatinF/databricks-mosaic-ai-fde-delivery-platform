from __future__ import annotations

import json
from pathlib import Path

from mosaic_fde import NOTICE, SEED

ROOT = Path(__file__).resolve().parents[2]
DATASET = ROOT / "datasets" / "policies.json"


def load_docs() -> list[dict]:
    payload = json.loads(DATASET.read_text(encoding="utf-8"))
    return list(payload["docs"])


def bronze() -> list[dict]:
    return [{"layer": "bronze", "notice": NOTICE, **doc} for doc in load_docs()]


def silver() -> list[dict]:
    rows = []
    for doc in bronze():
        text = doc["text"].replace("one-time code", "[REDACTED]")
        rows.append({**doc, "layer": "silver", "text": text, "engine": "stdlib_json_not_delta"})
    return rows


def gold() -> list[dict]:
    return [
        {
            "doc_id": row["doc_id"],
            "title": row["title"],
            "layer": "gold",
            "notice": NOTICE,
            "unity_catalog": "not-run",
        }
        for row in silver()
    ]


def checksum() -> str:
    import hashlib

    body = json.dumps({"seed": SEED, "n": len(load_docs())}, sort_keys=True).encode()
    return hashlib.sha256(body).hexdigest()


def chunks() -> list[dict]:
    rows = []
    for doc in silver():
        rows.append(
            {
                "chunk_id": f"{doc['doc_id']}-c0",
                "doc_id": doc["doc_id"],
                "title": doc["title"],
                "text": doc["text"],
                "notice": NOTICE,
            }
        )
    return rows
