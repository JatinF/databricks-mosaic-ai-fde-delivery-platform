from __future__ import annotations

import sqlite3
from pathlib import Path

from mosaic_fde.errors import LabError

ACTORS = {
    "lab-analyst": {"subject_id": "lab-analyst", "role": "analyst"},
    "lab-engineer": {"subject_id": "lab-engineer", "role": "engineer"},
    "lab-approver": {"subject_id": "lab-approver", "role": "approver"},
}


def require_actor(token: str) -> dict:
    if token not in ACTORS:
        raise LabError("unknown_actor", "unknown lab token")
    return ACTORS[token]


class Store:
    def __init__(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS cases (id INTEGER PRIMARY KEY, actor TEXT, status TEXT, note TEXT)"
        )
        self.conn.commit()

    def draft(self, actor: dict, note: str) -> dict:
        cur = self.conn.execute(
            "INSERT INTO cases(actor, status, note) VALUES (?,?,?)",
            (actor["subject_id"], "pending_approval", note),
        )
        self.conn.commit()
        return {"id": cur.lastrowid, "status": "pending_approval"}

    def open_case(self, actor: dict, case_id: int) -> dict:
        if actor["role"] != "approver":
            raise LabError("permission_denied", "only lab-approver can open a write")
        row = self.conn.execute("SELECT status FROM cases WHERE id=?", (case_id,)).fetchone()
        if row is None:
            raise LabError("not_found", "case missing")
        self.conn.execute("UPDATE cases SET status=? WHERE id=?", ("open", case_id))
        self.conn.commit()
        return {"id": case_id, "status": "open"}

    def close(self) -> None:
        self.conn.close()
