import requests

def free_places(base, item_id):
    url = f"{base}/tables/{item_id}"

    response = requests.get(url, timeout=10)

    if response.status_code == 404:
        return None

    response.raise_for_status()

    data = response.json()
    total = data["capacity"]["total"]
    taken = data["capacity"]["taken"]

    return max(0, total - taken)