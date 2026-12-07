"""Local JSON traces. Databricks MLflow tracking server is not-run."""

from __future__ import annotations

import json
from pathlib import Path

from mosaic_fde import NOTICE


def write(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    body = {"notice": NOTICE, "mlflow_databricks": "not-run", **payload}
    path.write_text(json.dumps(body, indent=2) + "\n", encoding="utf-8")
