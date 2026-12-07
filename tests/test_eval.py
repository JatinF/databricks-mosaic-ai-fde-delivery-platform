from pathlib import Path

from evaluation.golden import run
from security.store import Store


def test_golden_eval(tmp_path: Path) -> None:
    store = Store(tmp_path / "e.db")
    try:
        result = run(store)
        assert result["n"] == 5
        assert result["passed"] == 5
    finally:
        store.close()
