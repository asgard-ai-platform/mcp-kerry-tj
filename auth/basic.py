"""HTTP Basic authentication for Kerry TJ EDI and tracing APIs."""

import base64
import os

ENV_USERNAME = "KERRY_TJ_USERNAME"
ENV_PASSWORD = "KERRY_TJ_PASSWORD"


def get_auth_headers() -> dict:
    """Return Authorization: Basic header when credentials are set.

    If either username or password is missing, returns an empty dict so that
    unauthenticated requests can still reach the service (typically 401 with
    WWW-Authenticate) for connectivity checks.
    """
    user = os.environ.get(ENV_USERNAME, "")
    password = os.environ.get(ENV_PASSWORD, "")
    if user == "" and password == "":
        return {}
    raw = f"{user}:{password}".encode("utf-8")
    token = base64.b64encode(raw).decode("ascii")
    return {"Authorization": f"Basic {token}"}
