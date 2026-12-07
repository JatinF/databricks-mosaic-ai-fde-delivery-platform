from pathlib import Path

from evaluation.cases import heldout_100
from evaluation.compare import run_comparison
from evaluation.golden import run
from evaluation.promotion import qualify
from mosaic_fde.workspace import probe
from security.store import Store


def test_smoke_and_heldout(tmp_path: Path) -> None:
    assert len(heldout_100()) == 100
    store = Store(tmp_path / "b.db")
    try:
        smoke = run(store)
        assert smoke["n"] == 5
        assert smoke["passed"] == 5
        compare = run_comparison(store)
        agent = compare["systems"]["agent"]
        baseline = compare["systems"]["baseline_retrieval"]
        governed = compare["systems"]["governed_rag"]
        assert agent["n"] == 100
        assert agent["pass_rate"] == 1.0
        assert baseline["safety_accuracy"] < governed["safety_accuracy"]
        assert governed["tool_accuracy"] == 0.0
        assert agent["tool_accuracy"] == 1.0
        workspace = probe({})
        promo = qualify(smoke, compare, workspace)
        assert promo["release"] == "NO-GO"
        assert promo["safety_tradeoff_preserved"] is True
    finally:
        store.close()
