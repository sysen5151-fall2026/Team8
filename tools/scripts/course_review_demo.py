"""Run the course review demonstration against a locally started API."""
import json
from time import monotonic, sleep
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def request(path, payload=None):
    body = None if payload is None else json.dumps(payload).encode()
    req = Request("http://127.0.0.1:8000" + path, data=body,
                  headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=240) as response:
        return json.load(response)


def wait_review(path):
    deadline = monotonic() + 240
    while monotonic() < deadline:
        state = request(path)
        if state["status"] == "awaiting_review":
            return state
        if state["status"] in {"failed", "approved"}:
            raise RuntimeError(state)
        sleep(1)
    raise TimeoutError("Run did not reach human review")


def main():
    run = request("/runs", {
        "resume_text": "Alex Lee. Built a Python script to clean survey data and documented the results.",
        "job_description": "Data analyst. Use Python to clean survey data and communicate results."
    })
    path = "/runs/" + run["run_id"]
    first = wait_review(path)
    print(json.dumps(first["result"], indent=2))
    request(path + "/review", {"approved": False, "expected_version": first["version"],
                               "feedback": "Emphasize the documented Python survey-data work."})
    revised = wait_review(path)
    if revised["version"] <= first["version"]:
        raise RuntimeError("Revision did not advance the displayed version")
    try:
        request(path + "/review", {"approved": True, "expected_version": first["version"]})
    except HTTPError as error:
        if error.code != 409:
            raise
        print("Stale decision rejected (HTTP 409).")
    else:
        raise RuntimeError("Stale decision was accepted")
    print(json.dumps(revised["result"], indent=2))
    if input("Inspect the evidence. Type approve to approve this version: ").strip() != "approve":
        print("Left awaiting human review.")
        return
    request(path + "/review", {"approved": True, "expected_version": revised["version"]})
    saved = request(path)
    if saved["status"] != "approved":
        raise RuntimeError(saved)
    print("Persisted approval:", saved["run_id"], saved["version"])


if __name__ == "__main__":
    main()
