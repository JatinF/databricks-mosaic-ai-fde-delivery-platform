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

## What was run on this workstation

Local pytest **7 passed** in 0.14 s. Experiments duration **23.0072 ms**. Golden eval **5/5**. Gold docs **4**. Analyst cannot open an exception. Approver opened status `open`. Tokens **0**. Price **none**. Release **NO-GO**. Simulated pod 18/40 hours. Proposal 240 hours, price null.

Retrieval engine `lexical_not_mosaic_vector_search`. Agent engine `local_graph_not_agent_framework`. Eval engine `local_eval_not_mosaic_agent_eval`. Medallion engine `stdlib_json_not_delta`.

## Native Databricks / Mosaic (not-run)

Workspace, Unity Catalog, Delta, PySpark, Lakeflow, Vector Search, Agent Framework, AI Gateway, Model Serving, MLflow on Databricks, LangGraph, Temporal, Terraform apply, bundle deploy, OTel collector, Prometheus server, React dev server. Credentials sent: false.

## Repository layout

`src/lakehouse`, `src/vector_search`, `src/agents`, `src/tools`, `src/model_gateway`, `src/evaluation`, `src/security`, `src/delivery`, `notebooks`, `resources`, `pipelines`, `datasets`, `benchmarks`, `frontend`, `tests`, `infra/terraform`, `docs/customer-discovery`, `docs/deal-shaping`, `docs/delivery`, `docs/architecture`, `docs/enablement`, `reports`, `.github/workflows`, `databricks.yml`.

## Companion evaluation factory

Reusable metrics and the frozen 46-case trade-off live in
[applied-ai-data-eval-factory](https://github.com/JatinF/applied-ai-data-eval-factory).
That factory does not replace this lab's Mosaic not-run gates.

## License

MIT. Copyright 2026 Jatinder Singh.
