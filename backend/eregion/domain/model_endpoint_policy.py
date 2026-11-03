"""SYS-NF-02 -> C9-NF-01 / CR-10 (equivalence): pin model egress.

The configured base is operator-controlled. Validate every HTTP request, including
SDK retries; reject redirects and inherited proxy routing. This controls the
shared model transport, not arbitrary plugins or a hostile local administrator.
"""
from urllib.parse import urlsplit

import httpx


def validate_endpoint(endpoint: str) -> str:
    parts = urlsplit(endpoint)
    if (parts.scheme != "https" or not parts.hostname or parts.username or
            parts.password or parts.query or parts.fragment):
        raise ValueError("Approved model endpoint must be an HTTPS base URL without credentials, query or fragment.")
    if any(part in {".", ".."} for part in parts.path.split("/")) or "%" in parts.path:
        raise ValueError("Ambiguous model endpoint path.")
    return endpoint.rstrip("/")


def restricted_clients(endpoint: str, *, transport=None, async_transport=None):
    approved = validate_endpoint(endpoint)
    allowed = {approved + "/chat/completions", approved + "/responses"}

    def check(request: httpx.Request):
        if str(request.url) not in allowed:
            raise ValueError("Model request blocked: destination is not an approved inference endpoint.")

    async def async_check(request: httpx.Request):
        check(request)

    return (httpx.Client(follow_redirects=False, trust_env=False, transport=transport,
                         event_hooks={"request": [check]}),
            httpx.AsyncClient(follow_redirects=False, trust_env=False, transport=async_transport,
                              event_hooks={"request": [async_check]}))


def apply_endpoint_policy(settings, options):
    approved = str(settings.get("JOB_AGENT_APPROVED_MODEL_ENDPOINT") or "").strip()
    required = str(settings.get("JOB_AGENT_COURSE_PROFILE") or "") == "1"
    if not approved:
        if required:
            raise ValueError("Course profile requires JOB_AGENT_APPROVED_MODEL_ENDPOINT.")
        return
    approved = validate_endpoint(approved)
    actual = str(options.get("base_url") or "https://api.openai.com/v1").rstrip("/")
    if actual != approved:
        raise ValueError("Configured model base URL is not the approved endpoint.")
    # Explicit base overrides any SDK-specific inherited environment variable.
    options["base_url"] = approved
    options["http_client"], options["http_async_client"] = restricted_clients(approved)
