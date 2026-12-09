"""Architecture diagram definitions.

Writes docs/diagrams/sketch-*.svg. Edit the specs here, never the SVGs.
Output is deterministic (seeded jitter).
"""

from pathlib import Path

from sketch import write_all

OUT = Path(__file__).resolve().parent

DIAGRAMS = {
    "sketch-architecture": {
        "title": "Harborline delivery: what runs locally, what needs a workspace",
        "subtitle": "Simulated engagement. Policies and tickets are fixtures. Retrieval is "
        "lexical and the agent is a local tool graph.",
        "rows": [
            {
                "groups": [
                    {
                        "label": "Delivery",
                        "color": "gray",
                        "frac": 1,
                        "cols": 2,
                        "boxes": [
                            ("sp", "Simulated sponsor", None, "white"),
                            ("fde", "FDE pod", "3 engineers · 18/40 h", "white"),
                        ],
                    },
                    {
                        "label": "Users",
                        "color": "gray",
                        "frac": 1,
                        "cols": 2,
                        "boxes": [
                            ("an", "Analyst", "lab-analyst", "white"),
                            ("ap", "Human approver", "lab-approver", "white"),
                        ],
                    },
                ]
            },
            {
                "groups": [
                    {
                        "label": "Lakehouse (measured)",
                        "color": "green",
                        "frac": 1,
                        "cols": 1,
                        "boxes": [
                            ("lake", "JSON medallion", "bronze → silver → gold", "green"),
                        ],
                    },
                    {
                        "label": "Serving",
                        "color": "blue",
                        "frac": 1,
                        "cols": 2,
                        "boxes": [
                            ("dash", "React dashboard", "tsc --noEmit only", "white"),
                            ("api", "FastAPI :8774", "bearer → role", "blue"),
                        ],
                    },
                ]
            },
            {
                "label": "Agent path (measured on this host)",
                "color": "green",
                "boxes": [
                    ("eval", "Golden eval", "100 held-out cases", "green"),
                    ("rag", "Lexical retrieval", "lexical_not_mosaic_vector_search", "green"),
                    ("agent", "Local tool graph", "route → retrieve → act", "green"),
                    ("store", "SQLite approvals", "pending_approval", "yellow"),
                ],
            },
            {
                "label": "Needs a Databricks workspace (no token on this host)",
                "color": "gray",
                "fill": "white",
                "dash": "6 5",
                "boxes": [
                    ("vs", "Vector Search", None),
                    ("af", "Agent Framework", None),
                    ("gw", "AI Gateway", None),
                    ("ms", "Model Serving", None),
                    ("uc", "Unity Catalog", None),
                    ("tf", "Terraform apply", None),
                ],
            },
        ],
        "edges": [
            ("an", "api", "ask"),
            ("ap", "api", "open case"),
            ("dash", "api", None, {"dash": True}),
            ("api", "agent", None),
            ("fde", "lake", "load docs"),
            ("agent", "rag", None),
            ("agent", "store", "draft"),
            ("eval", "rag", "scores"),
        ],
        "notes": [
            "Held-out pass rate: baseline_retrieval 0.55 · governed_rag 0.85 · agent 1.0.",
        ],
    },
    "sketch-agent-request": {
        "title": "One request through the local tool graph",
        "subtitle": "src/agents/graph.py. Every reply carries the notice and the steps taken.",
        "rows": [
            {
                "label": None,
                "chain": True,
                "boxes": [
                    ("q", "Question", "bearer token → actor", "white"),
                    ("r", "route", "local-lexical-v1", "blue"),
                    ("ret", "retrieve", "lexical hits", "blue"),
                    ("c", "Injection or\nout of scope?", None, "yellow"),
                ],
            },
            {
                "label": None,
                "boxes": [
                    ("abs", "abstain", "injection_or_out_of_scope", "red"),
                    ("ex", "Asks for an\nexception?", "\"exception\" or 10000", "yellow"),
                ],
            },
            {
                "label": None,
                "boxes": [
                    ("ans", "answer", "with citations", "green"),
                    ("dr", "draft_exception", "SQLite row · pending_approval", "orange"),
                ],
            },
            {
                "label": None,
                "boxes": [
                    ("deny", "Analyst / engineer", "cannot open the write", "red"),
                    ("open", "lab-approver", "opens the case", "green"),
                ],
            },
        ],
        "edges": [
            ("c", "abs", "yes"),
            ("c", "ex", "no"),
            ("ex", "ans", "no"),
            ("ex", "dr", "yes"),
            ("dr", "open", "approve"),
            ("dr", "deny", "denied", {"dash": True}),
        ],
    },
}

if __name__ == "__main__":
    write_all(DIAGRAMS, OUT)
