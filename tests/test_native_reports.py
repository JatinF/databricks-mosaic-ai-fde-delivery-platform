import json
from pathlib import Path

from mosaic_fde.native_reports import write_all


def test_blocked_evidence_files(tmp_path: Path) -> None:
    compare = {
        "dataset": "eval-v1-heldout-100",
        "n": 100,
        "systems": {
            "agent": {"pass_rate": 1.0},
            "baseline_retrieval": {},
            "governed_rag": {},
        },
    }
    write_all(tmp_path, compare, {"passed": 5, "n": 5})
    payload = json.loads((tmp_path / "reports" / "vector-search-results.json").read_text(encoding="utf-8"))
    assert payload["status"] == "BLOCKED"
    assert payload["executed"] is False
    assert payload["credentials_sent"] is False
    assert (tmp_path / "benchmarks" / "native-benchmark.json").exists()
    assert "NO-GO" in (tmp_path / "reports" / "release-qualification.md").read_text(encoding="utf-8")
