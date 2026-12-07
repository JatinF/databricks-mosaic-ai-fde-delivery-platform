# Architecture

Harborline is a **simulated** consulting engagement. Mosaic AI Vector Search, Agent Framework, AI Gateway, Model Serving, LangGraph, Temporal, Terraform apply, and bundle deploy are not-run.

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

ADR-0001 accepts the local stand-in until a workspace token exists and is used without storing secrets.
