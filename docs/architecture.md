# Architecture

Harborline is a **simulated** consulting engagement. Mosaic AI Vector Search, Agent Framework, AI Gateway, and Model Serving are not-run.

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
