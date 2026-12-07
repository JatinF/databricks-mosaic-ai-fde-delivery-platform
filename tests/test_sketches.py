from pathlib import Path

from pipelines.harborline_lakeflow import PIPELINE


def test_lakeflow_unapplied() -> None:
    assert PIPELINE["applied"] is False
    assert PIPELINE["engine"] == "lakeflow_not_run"


def test_terraform_unapplied() -> None:
    text = Path("infra/terraform/main.tf").read_text(encoding="utf-8")
    assert "value = false" in text
    assert "terraform apply" in Path("infra/terraform/README.md").read_text(encoding="utf-8").lower()


def test_bundle_unapplied() -> None:
    text = Path("databricks.yml").read_text(encoding="utf-8")
    assert "applied: false" in text
