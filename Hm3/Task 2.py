import asyncio

routes = [("Борис", 0.30, 40), ("Кот", 0.05, 7), ("Зоя", 0.15, 25)]


async def scout(name, delay, gold, finished):
    await asyncio.sleep(delay)
    finished.append(name) 
    return name, gold


async def collect_report(routes):
    finished = []
    tasks = [scout(name, delay, gold, finished) for name, delay, gold in routes]
    report = await asyncio.gather(*tasks)
    return report, finished


async def main():
    report, finished = await collect_report(routes)
    print("Отчёт (порядок routes):", report)
    print("Кто вернулся по порядку:", finished)
    print("Пустой список:", await collect_report([]))

    log = []
    task = asyncio.create_task(scout("Тестовый разведчик", 0.01, 3, log))
    first = await task
    second = await task
    print("Результат двух await одной Task:", first, second)
    print("Записи в finished:", log)


if __name__ == "__main__":
    asyncio.run(main())
