from lakehouse.incremental import merge_docs
from mosaic_fde.workspace import probe


def test_probe_not_run() -> None:
    out = probe({})
    assert out["status"] == "NOT RUN"
    assert out["credentials_sent"] is False


def test_probe_refuses_to_send_token() -> None:
    out = probe({"DATABRICKS_HOST": "https://example.cloud.databricks.com", "DATABRICKS_TOKEN": "x"})
    assert out["status"] == "FAILED"
    assert out["credentials_sent"] is False


def test_local_merge() -> None:
    current = [{"doc_id": "POL-401", "text": "a"}]
    incoming = [{"doc_id": "POL-401", "text": "b"}, {"doc_id": "POL-999", "text": "c"}]
    out = merge_docs(current, incoming)
    assert out["updated"] == 1
    assert out["inserted"] == 1
    assert out["delta_lake"] == "not-run"
