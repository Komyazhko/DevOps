import asyncio
import hashlib
from collections import defaultdict

def _file_hash(path):
    digest = hashlib.sha256()

    with open(path, "rb") as file:
        while True:
            block = file.read(64 * 1024)

            if not block:
                break

            digest.update(block)

    return digest.hexdigest()

async def duplicates(paths, limit):
    if type(limit) is not int or limit < 1:
        raise ValueError("limit должен быть целым числом не меньше 1")

    semaphore = asyncio.Semaphore(limit)

    async def process(path):
        async with semaphore:
            try:
                return path, await asyncio.to_thread(_file_hash, path)
            except FileNotFoundError:
                return path, None

    results = await asyncio.gather(
        *(process(path) for path in paths)
    )

    groups = defaultdict(list)

    for path, digest in results:
        if digest is not None:
            groups[digest].append(path)

    duplicates_list = [
        sorted(group)
        for group in groups.values()
        if len(group) >= 2
    ]

    return sorted(duplicates_list, key=lambda group: group[0])