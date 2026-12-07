from __future__ import annotations

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel, Field

from agents.graph import handle
from delivery.commercial import estimate
from delivery.pod import snapshot
from mosaic_fde import NOTICE, __version__
from mosaic_fde.errors import LabError
from mosaic_fde.gates import report
from mosaic_fde.observability import inc_ask, prometheus_text
from security.store import Store, require_actor


class AskIn(BaseModel):
    question: str = Field(min_length=1, max_length=2000)


def create_app(db_path: Path | None = None) -> FastAPI:
    store = Store(db_path or Path("var/mosaic.db"))

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        yield
        store.close()

    app = FastAPI(title="Mosaic AI FDE Delivery Lab", version=__version__, lifespan=lifespan)

    def actor_from(request: Request) -> dict:
        header = request.headers.get("authorization", "")
        if not header.lower().startswith("bearer "):
            raise HTTPException(status_code=401, detail="lab bearer token required")
        try:
            return require_actor(header.split(" ", 1)[1].strip())
        except LabError as exc:
            raise HTTPException(status_code=401, detail=exc.message) from exc

    @app.get("/health/live")
    def live() -> dict:
        return {"status": "live", "notice": NOTICE}

    @app.get("/metrics")
    def metrics() -> PlainTextResponse:
        return PlainTextResponse(prometheus_text(), media_type="text/plain; version=0.0.4")

    @app.get("/api/v1/gates")
    def gates() -> dict:
        return report()

    @app.get("/api/v1/delivery")
    def delivery() -> dict:
        return snapshot()

    @app.get("/api/v1/proposal")
    def proposal() -> dict:
        return estimate()

    @app.post("/api/v1/ask")
    def ask(body: AskIn, request: Request) -> dict:
        inc_ask()
        return handle(store, actor_from(request), body.question)

    @app.post("/api/v1/cases/{case_id}/open")
    def open_case(case_id: int, request: Request) -> dict:
        try:
            return store.open_case(actor_from(request), case_id)
        except LabError as exc:
            status = 403 if exc.code == "permission_denied" else 404
            raise HTTPException(status_code=status, detail={"error": exc.code}) from exc

    return app
