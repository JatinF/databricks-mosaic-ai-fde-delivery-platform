"""Local incremental upsert by doc_id. Spark MERGE INTO and Delta Lake are not-run."""

from __future__ import annotations

from mosaic_fde import NOTICE


def merge_docs(current: list[dict], incoming: list[dict]) -> dict:
    index = {row["doc_id"]: row for row in current}
    inserted = 0
    updated = 0
    for row in incoming:
        doc_id = row["doc_id"]
        if doc_id in index:
            index[doc_id] = {**index[doc_id], **row, "merge": "updated"}
            updated += 1
        else:
            index[doc_id] = {**row, "merge": "inserted"}
            inserted += 1
    return {
        "notice": NOTICE,
        "engine": "stdlib_upsert_not_delta_merge",
        "delta_lake": "not-run",
        "pyspark": "not-run",
        "inserted": inserted,
        "updated": updated,
        "rows": list(index.values()),
    }
