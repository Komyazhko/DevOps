import asyncio


async def teleport_all(passengers, limit=3):
    if limit < 1:
        raise ValueError("limit должен быть не меньше 1")
    if not passengers:
        return [], 0

    semaphore = asyncio.Semaphore(limit)
    arrived = [None] * len(passengers)
    active = 0
    peak = 0

    async def teleport(index, name):
        nonlocal active, peak
        async with semaphore:
            active += 1
            peak = max(peak, active)
            try:
                await asyncio.sleep(0.1)
                arrived[index] = name
            finally:
                active -= 1

    tasks = [
        asyncio.create_task(teleport(i, name))
        for i, name in enumerate(passengers)
    ]
    await asyncio.gather(*tasks)
    return arrived, peak


async def main():
    passengers = [f"Гоблин-{i}" for i in range(1, 9)]
    print("limit=3:", await teleport_all(passengers, limit=3))
    print("limit=1:", await teleport_all(passengers, limit=1))
    print("Пусто:", await teleport_all([], limit=3))


if __name__ == "__main__":
    asyncio.run(main())
