import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError

def submit_job(base, ref, action):
    url = f"{base}/jobs"

    body = json.dumps({
        "ref": ref,
        "action": action
    }).encode("utf-8")

    request = Request(
        url,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urlopen(request, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))
            return data["job_id"]

    except HTTPError as error:
        if error.code == 422:
            return None
        raise