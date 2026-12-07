# Databricks Mosaic AI FDE Delivery Platform

Simulated Harborline engagement for a Deloitte Lead FDE / Mosaic AI delivery story. Policies and tickets are fixtures. This is not a Databricks customer, not a Deloitte client, and not a signed SOW.

`SYNTHETIC_MOSAIC_NOT_A_DATABRICKS_CUSTOMER`  
`SIMULATED_ENGAGEMENT_HARBORLINE`

Published tree: [https://github.com/JatinF/databricks-mosaic-ai-fde-delivery-platform](https://github.com/JatinF/databricks-mosaic-ai-fde-delivery-platform)

Mosaic AI Vector Search, Agent Framework, AI Gateway, Model Serving, and Unity Catalog are **not-run**. Retrieval is lexical. Agents are local tools.

## Architecture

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

  subgraph localBand[LOCAL measured]
    discNode[Discovery and SOW]
    ragNode[Lexical retrieval]
    agentNode[Local tools]
    evalNode[Golden eval]
    storeNode[SQLite approvals]
  end

  subgraph mosaicBand[Mosaic AI not-run]
    vsNode[Vector Search]
    afNode[Agent Framework]
    gwNode[AI Gateway]
    serveNode[Model Serving]
    ucNode[Unity Catalog]
  end

  sponsorNode --> discNode
  fdeNode --> discNode
  analystNode --> apiNode --> agentNode
  approverNode --> apiNode
  agentNode --> ragNode
  agentNode --> storeNode
  storeNode -->|pending_approval| approverNode
  evalNode --> agentNode
  mosaicBand -.->|no workspace token| apiNode
```

## Quick start

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m mosaic_fde.experiments
```

## What was run on this workstation

Local pytest **2 passed** in 0.10 s. Experiments duration **28.116 ms**. Golden eval **5/5** (`pass_rate` 1.0): lockout cites POL-401, injection abstains, invoice exception drafts, weather abstains, vendor onboarding cites POL-330. Analyst cannot open an exception (`analyst_cannot_open` true). Approver opened status `open`. Tokens **0**. Price **none**. Release **NO-GO**.

Simulated Harborline pod: 40 capacity hours, 18 allocated, milestones M3 Vector Search and M4 serving `blocked_not_run`. Proposal total hours 240, price null.

Retrieval engine is `lexical_not_mosaic_vector_search`. Agent engine is `local_tools_not_agent_framework`. Eval engine is `local_eval_not_mosaic_agent_eval`.

## Native Databricks / Mosaic (not-run)

| Gate | Status |
| --- | --- |
| Databricks workspace | not-run |
| Unity Catalog | not-run |
| Mosaic AI Vector Search | not-run |
| Agent Framework | not-run |
| AI Gateway | not-run |
| Model Serving | not-run |
| MLflow on Databricks | not-run |
| Credentials sent | false |
| Deployment | NO-GO |

Local stand-ins: four policy chunks, SQLite approvals, JSON traces under `observability/trace.json`.

## Modules

See [docs/modules.md](docs/modules.md). Discovery, SOW, and adoption notes are **simulated** artifacts.

## License

MIT. Copyright 2026 Jatinder Singh.
