"""Lakeflow sketch. This file is parsed in tests. It is not executed as a Databricks pipeline."""

from __future__ import annotations

PIPELINE = {
    "name": "harborline_medallion",
    "engine": "lakeflow_not_run",
    "applied": False,
    "layers": ["bronze", "silver", "gold"],
}
