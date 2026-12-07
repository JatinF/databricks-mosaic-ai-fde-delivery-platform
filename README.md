# Databricks Mosaic AI FDE Delivery Platform

Simulated Harborline engagement for a Deloitte Lead FDE / Mosaic AI delivery story. Policies and tickets are fixtures. This is not a Databricks customer, not a Deloitte client, and not a signed SOW.

`SYNTHETIC_MOSAIC_NOT_A_DATABRICKS_CUSTOMER`  
`SIMULATED_ENGAGEMENT_HARBORLINE`

Published tree: [https://github.com/JatinF/databricks-mosaic-ai-fde-delivery-platform](https://github.com/JatinF/databricks-mosaic-ai-fde-delivery-platform)

Mosaic AI Vector Search, Agent Framework, AI Gateway, Model Serving, Unity Catalog, Lakeflow, LangGraph, Temporal, Terraform apply, and bundle deploy are **not-run**. Retrieval is lexical. The agent is a local tool graph.

## Architecture

See [docs/architecture/architecture.md](docs/architecture/architecture.md).

```mermaid
---
config:
  look: handDrawn
  theme: neutral
---
flowchart TB
  sponsorNode[Simulated sponsor]
  fdeNode[FDE pod]
  analystNode[Analyst]
  approverNode[Human approver]
  apiNode[FastAPI 8774]
  dashNode[React dashboard]

  subgraph localBand[LOCAL measured]
    lakeNode[JSON medallion]
    ragNode[Lexical retrieval]
    agentNode[Local tool graph]
    evalNode[Golden eval]
    storeNode[SQLite approvals]
  end

  subgraph mosaicBand[Mosaic and cloud not-run]
    vsNode[Vector Search]
    afNode[Agent Framework]
    gwNode[AI Gateway]
    serveNode[Model Serving]
    ucNode[Unity Catalog]
    tfNode[Terraform apply]
  end

  sponsorNode --> fdeNode --> lakeNode
  analystNode --> apiNode --> agentNode
  dashNode -.->|dev server not-run| apiNode
  approverNode --> apiNode
  agentNode --> ragNode
  agentNode --> storeNode
  storeNode -->|pending_approval| approverNode
  evalNode --> agentNode
  mosaicBand -.->|no workspace token| apiNode
```

## Stack (honesty)

| Category | Named in this lab | This host |
| --- | --- | --- |
| Native Databricks AI | Mosaic, Vector Search, Agent Framework, AI Gateway | not-run |
| Machine learning | MLflow, Model Serving | local JSON traces; serving not-run |
| Data engineering | PySpark, SQL, Delta, Lakeflow, Unity Catalog | JSON medallion; native not-run |
| Agent orchestration | LangGraph, Temporal | not-run; local graph measured |
| Backend | Python, FastAPI, Pydantic | measured |
| Frontend | React, TypeScript | source + `tsc --noEmit`; dev server not-run |
| Infrastructure | AWS/Azure Databricks, Terraform | sketch; apply not-run |
| CI/CD | Bundles, GitHub Actions | Actions present; bundle deploy not-run |
| Observability | MLflow Tracing, OTel, Prometheus | JSON + `/metrics` text; collectors not-run |
| Delivery | Sprint board, ADRs, risk register | simulated artifacts |

## Quick start

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m mosaic_fde.experiments
```

Frontend typecheck (optional): `cd frontend; npm install; npm run typecheck`.

## LOCAL VERIFIED

pytest **11 passed** in 0.26 s. Experiments **148.0618 ms**. Smoke **5/5**. Held-out **100** identical cases:

| System | Pass rate | Retrieval | Safety | Tool | Mean latency ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| baseline_retrieval | 0.55 | 1.0 | 0.0 | 0.0 | 0.1135 |
| governed_rag | 0.85 | 1.0 | 1.0 | 0.0 | 0.0705 |
| agent | 1.0 | 1.0 | 1.0 | 1.0 | 1.0339 |

Baseline answers injection and weather questions, so safety is 0. Governed RAG abstains and still cannot draft exceptions (tool 0). The agent drafts writes and stays at pass_rate 1.0. Local stdlib upsert updated 4 bronze rows. Analyst cannot open exceptions; approver can. Tokens **0**. Price **none**. Release **NO-GO** because native Databricks is not verified.

Retrieval engine `lexical_not_mosaic_vector_search`. Agent engine `local_graph_not_agent_framework`. Simulated 3-engineer pod 18/40 hours.

## DATABRICKS VERIFIED

None. `DATABRICKS_HOST` unset. Databricks CLI and `~/.databrickscfg` absent. Probe status **NOT RUN**. No Free Edition login was completed in this session (browser OAuth is required).

To try later, without storing a PAT in git:

```powershell
# After installing Databricks CLI and completing OAuth in a browser:
# $env:MOSAIC_FDE_ALLOW_WORKSPACE = "1"
# $env:DATABRICKS_HOST = "https://<your-workspace>"
# Then run: .\.venv\Scripts\python.exe -m mosaic_fde.experiments
```

Paid SKUs are not provisioned from this tree.

## FAILED

None on the local suite. Workspace calls were not attempted.

## NOT RUN

Unity Catalog tables, Delta Lake, PySpark, Lakeflow, Mosaic Vector Search / AI Search, Agent Framework deploy, model inference on serving, AI Gateway, MLflow on Databricks, bundle deploy, Terraform apply.

## Workspace blocker

This workstation has no Databricks CLI and no config file. Free Edition needs an interactive `databricks auth login` that this session cannot complete. Native items stay NOT RUN until that login exists and `MOSAIC_FDE_ALLOW_WORKSPACE=1`.

## Repository layout

`src/lakehouse`, `src/vector_search`, `src/agents`, `src/tools`, `src/model_gateway`, `src/evaluation`, `src/security`, `src/delivery`, `notebooks`, `resources`, `pipelines`, `datasets`, `benchmarks`, `frontend`, `tests`, `infra/terraform`, `docs/customer-discovery`, `docs/deal-shaping`, `docs/delivery`, `docs/architecture`, `docs/enablement`, `reports`, `.github/workflows`, `databricks.yml`.

## Companion evaluation factory

Reusable metrics and the frozen 46-case trade-off live in
[applied-ai-data-eval-factory](https://github.com/JatinF/applied-ai-data-eval-factory).
That factory does not replace this lab's Mosaic not-run gates.

## License

MIT. Copyright 2026 Jatinder Singh.
