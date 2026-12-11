import asyncio
import time

order = [("эспрессо", 0.3), ("чай", 0.2), ("какао", 0.4)]


async def brew(name, delay):
    print(f"Готовлю: {name}")
    await asyncio.sleep(delay)
    print(f"Готово: {name}")
    return name


async def make_order(order, concurrent=False):
    if not order:
        return []

    if not concurrent:
        results = []
        for name, delay in order:
            results.append(await brew(name, delay))
        return results

    tasks = [asyncio.create_task(brew(name, delay)) for name, delay in order]
    return await asyncio.gather(*tasks)


async def timed_order(order, concurrent):
    start = time.perf_counter()
    result = await make_order(order, concurrent=concurrent)
    elapsed = time.perf_counter() - start
    print(f"{'Параллельно' if concurrent else 'По очереди'}: {elapsed:.3f} с")
    print("Результат:", result)


async def main():
    await timed_order(order, concurrent=False)
    print()
    await timed_order(order, concurrent=True)
    print("Пустой заказ:", await make_order([], concurrent=True))


if __name__ == "__main__":
    asyncio.run(main())
