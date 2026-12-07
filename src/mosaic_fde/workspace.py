"""Workspace probe. Tokens are never written to reports."""

from __future__ import annotations

import os
from collections.abc import Mapping

from mosaic_fde import ENGAGEMENT, NOTICE


def probe(env: Mapping[str, str] | None = None) -> dict:
    source = os.environ if env is None else env
    host = source.get("DATABRICKS_HOST", "").strip()
    token_present = bool(source.get("DATABRICKS_TOKEN", "").strip())
    allow = source.get("MOSAIC_FDE_ALLOW_WORKSPACE", "").strip() == "1"
    if host == "" and not token_present:
        return {
            "notice": NOTICE,
            "engagement": ENGAGEMENT,
            "status": "NOT RUN",
            "reason": "DATABRICKS_HOST unset and no token; CLI config absent",
            "credentials_sent": False,
            "paid_resources_provisioned": False,
            "current_user": None,
            "features": {},
        }
    if not allow:
        return {
            "notice": NOTICE,
            "engagement": ENGAGEMENT,
            "status": "FAILED",
            "reason": "workspace env present but MOSAIC_FDE_ALLOW_WORKSPACE is not 1; token not sent",
            "credentials_sent": False,
            "paid_resources_provisioned": False,
            "host_configured": True,
            "current_user": None,
            "features": {},
        }
    try:
        from databricks.sdk import WorkspaceClient
    except ImportError:
        return {
            "notice": NOTICE,
            "engagement": ENGAGEMENT,
            "status": "FAILED",
            "reason": "databricks-sdk not installed",
            "credentials_sent": False,
            "paid_resources_provisioned": False,
            "current_user": None,
            "features": {},
        }
    try:
        client = WorkspaceClient(host=host, token=source.get("DATABRICKS_TOKEN", ""))
        me = client.current_user.me()
        user = getattr(me, "user_name", None) or getattr(me, "display_name", None)
        sanitized = user.split("@")[-1] if isinstance(user, str) and "@" in user else "present"
        return {
            "notice": NOTICE,
            "engagement": ENGAGEMENT,
            "status": "DATABRICKS VERIFIED",
            "reason": "current_user.me succeeded",
            "credentials_sent": True,
            "paid_resources_provisioned": False,
            "current_user": sanitized,
            "features": {},
        }
    except Exception as exc:  # noqa: BLE001
        return {
            "notice": NOTICE,
            "engagement": ENGAGEMENT,
            "status": "FAILED",
            "reason": type(exc).__name__,
            "credentials_sent": True,
            "paid_resources_provisioned": False,
            "current_user": None,
            "features": {},
        }
