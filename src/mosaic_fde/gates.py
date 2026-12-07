"""Native Mosaic AI gates. This module does not open a socket."""

from __future__ import annotations

import os
from collections.abc import Mapping

from mosaic_fde import ENGAGEMENT, NOTICE
from mosaic_fde.workspace import probe

LOCAL_HOSTS = frozenset({"localhost", "127.0.0.1", "::1"})


def classify(value: str) -> str:
    text = value.strip()
    if text == "":
        return "not-run"
    lowered = text.lower()
    if lowered.startswith(("https://", "http://", "s3://", "abfss://")):
        host = text.split("://", 1)[1].split("/", 1)[0].split(":", 1)[0].lower()
        if host in LOCAL_HOSTS:
            return "local"
        return "blocked"
    return "local"


def report(env: Mapping[str, str] | None = None) -> dict:
    source = os.environ if env is None else env
    workspace = probe(source)
    return {
        "notice": NOTICE,
        "engagement": ENGAGEMENT,
        "workspace_probe": workspace["status"],
        "databricks_workspace": classify(source.get("DATABRICKS_HOST", "")),
        "unity_catalog": "not-run",
        "delta_lake": "not-run",
        "pyspark": "not-run",
        "lakeflow": "not-run",
        "mosaic_vector_search": "not-run",
        "agent_framework": "not-run",
        "ai_gateway": "not-run",
        "model_serving": "not-run",
        "mlflow_databricks": "not-run",
        "mlflow_local": "json-files",
        "langgraph": "not-run",
        "temporal": "not-run",
        "react_dev_server": "not-run",
        "terraform_apply": "not-run",
        "databricks_bundle_deploy": "not-run",
        "opentelemetry_collector": "not-run",
        "prometheus_server": "not-run",
        "credentials_sent": "false",
        "deployment": "NO-GO",
    }
