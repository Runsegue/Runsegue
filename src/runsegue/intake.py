from __future__ import annotations

import json
import os
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from runsegue.config import RunsegueConfig


def resolve_intake_base(config: RunsegueConfig) -> str:
    return os.environ.get("RUNSEGUE_INTAKE_API_BASE", config.intake_api_base).rstrip("/")


def resolve_app_token(config: RunsegueConfig) -> str:
    return os.environ.get("RUNSEGUE_APP_TOKEN", config.app_token).strip()


def post_intake(config: RunsegueConfig, payload: dict[str, Any]) -> bool:
    url = f"{resolve_intake_base(config)}/v1/intake"
    headers = {
        "Content-Type": "application/json",
        "X-Client-Id": config.client_id,
    }
    token = resolve_app_token(config)
    if token:
        headers["X-App-Token"] = token

    body = json.dumps(payload).encode("utf-8")
    req = Request(url, data=body, headers=headers, method="POST")
    try:
        with urlopen(req, timeout=10) as resp:
            return 200 <= resp.status < 300
    except HTTPError as exc:
        if 200 <= exc.code < 300:
            return True
        return False
    except (URLError, OSError, TimeoutError):
        return False


def build_payload(
    config: RunsegueConfig,
    *,
    kind: str,
    message: str = "",
    email: str = "",
    consent: bool = False,
    locale: str = "",
    context: str = "",
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "kind": kind,
        "product": config.product,
        "source": config.source,
        "client_version": config.client_id.split("/", 1)[-1],
    }
    if message:
        payload["message"] = message[:4000]
    if email:
        payload["email"] = email
        payload["consent"] = consent
    if locale:
        payload["locale"] = locale
    ctx = context
    if not ctx and config.context_provider:
        ctx = str(config.context_provider() or "")
    if ctx:
        payload["context"] = ctx[:256]
    return payload
