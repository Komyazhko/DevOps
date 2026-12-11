import requests

def can_open(base, key, media_type):
    url = f"{base}/assets/{key}"

    response = requests.head(url, timeout=10)

    if response.status_code == 404:
        return False

    if response.status_code == 403:
        return None

    response.raise_for_status()

    size = int(response.headers["Content-Length"])

    content_type = response.headers["Content-Type"]
    content_type = content_type.split(";")[0].strip().lower()

    expected_type = media_type.strip().lower()

    return size > 0 and content_type == expected_type