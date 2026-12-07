from pathlib import Path

from mosaic_fde.eval import run
from mosaic_fde.governance import Store


def test_golden_eval(tmp_path: Path) -> None:
    store = Store(tmp_path / "e.db")
    try:
        result = run(store)
        assert result["n"] == 5
        assert result["passed"] == 5
        assert result["engine"] == "local_eval_not_mosaic_agent_eval"
    finally:
        store.close()
