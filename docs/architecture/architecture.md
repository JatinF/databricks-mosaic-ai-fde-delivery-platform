# Architecture

Harborline is a **simulated** consulting engagement. Mosaic AI Vector Search, Agent Framework, AI Gateway, Model Serving, LangGraph, Temporal, Terraform apply, and bundle deploy are not-run.

![Harborline delivery: delivery pod and users, the FastAPI service, the measured agent path, and the Databricks services that need a workspace.](../diagrams/sketch-architecture.svg)

![One request through the local tool graph: route, retrieve, abstain, answer, or draft an exception for the approver.](../diagrams/sketch-agent-request.svg)

ADR-0001 accepts the local stand-in until a workspace token exists and is used without storing secrets.
