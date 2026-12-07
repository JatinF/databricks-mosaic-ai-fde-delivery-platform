"""In-process counters. OpenTelemetry collector and Prometheus server are not-run."""

from __future__ import annotations

from mosaic_fde import NOTICE

asks = 0


def inc_ask() -> None:
    global asks
    asks += 1


def prometheus_text() -> str:
    return (
        f"# HELP mosaic_fde_asks_total Local ask calls\n"
        f"# TYPE mosaic_fde_asks_total counter\n"
        f"mosaic_fde_asks_total {asks}\n"
        f"# notice {NOTICE}\n"
        f"# prometheus_server not-run\n"
    )
