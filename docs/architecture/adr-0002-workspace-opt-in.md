# ADR-0002 Workspace opt-in

Status: accepted

The lab process does not send `DATABRICKS_TOKEN` unless `MOSAIC_FDE_ALLOW_WORKSPACE=1`. Reports store only a sanitized user domain, never a token. Paid SKUs are not provisioned from this tree.
