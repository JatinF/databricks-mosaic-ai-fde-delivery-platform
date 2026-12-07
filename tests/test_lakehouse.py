from lakehouse.medallion import bronze, gold, silver
from model_gateway.router import route


def test_medallion_layers() -> None:
    assert len(bronze()) == 4
    assert all(row["engine"] == "stdlib_json_not_delta" for row in silver())
    assert len(gold()) == 4
    assert gold()[0]["unity_catalog"] == "not-run"


def test_gateway_allows_local_only() -> None:
    assert route("local-lexical-v1")["allowed"] is True
    assert route("databricks-serving")["allowed"] is False
    assert route("databricks-serving")["ai_gateway"] == "not-run"
