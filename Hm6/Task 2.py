import json
from urllib.request import urlopen
from urllib.parse import urlencode

def available_ids(base, section, phrase):
    params = urlencode({
        "section": section,
        "q": phrase
    })

    url = f"{base}/search?{params}"

    with urlopen(url, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    result = {
        item["id"]
        for item in data["items"]
        if item["available"] is True
    }

    return sorted(result)
