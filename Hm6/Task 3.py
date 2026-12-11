import requests

def missing_numbers(base, first, last):
    numbers = set()
    page = 1

    while page is not None:
        url = f"{base}/feed"

        response = requests.get(
            url,
            params={"page": page},
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        for item in data["items"]:
            numbers.add(item["number"])

        page = data["next_page"]

    return [
        number
        for number in range(first, last + 1)
        if number not in numbers
    ]