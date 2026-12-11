import requests

def release_state(base, run_id, sha):
    run_url = f"{base}/runs/{run_id}"

    response = requests.get(run_url, timeout=10)

    if response.status_code != 200:
        return "UNKNOWN"

    run = response.json()

    if run["head_sha"] != sha:
        return "UNKNOWN"

    status = run["status"]
    conclusion = run["conclusion"]

    if status in ("queued", "in_progress") and conclusion is None:
        return "WAIT"

    if status == "completed":
        if conclusion in ("failure", "cancelled", "timed_out"):
            return "HOLD"

        if conclusion != "success":
            return "UNKNOWN"

    else:
        return "UNKNOWN"

    metrics_url = f"{base}/api/v1/query"

    metrics_response = requests.get(
        metrics_url,
        params={"query": 'up{job="board"}'},
        timeout=10
    )

    if metrics_response.status_code != 200:
        return "UNKNOWN"

    metrics = metrics_response.json()

    if metrics.get("status") != "success":
        return "UNKNOWN"

    data = metrics.get("data", {})

    if data.get("resultType") != "vector":
        return "UNKNOWN"

    rows = [
        item
        for item in data.get("result", [])
        if item.get("metric", {}).get("instance") == "board-a"
    ]

    if len(rows) != 1:
        return "UNKNOWN"

    value = rows[0].get("value", [])

    if len(value) != 2:
        return "UNKNOWN"

    if value[1] == "1":
        return "READY"

    if value[1] == "0":
        return "HOLD"

    return "UNKNOWN"