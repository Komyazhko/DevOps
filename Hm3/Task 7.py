import asyncio

members = [("маг", 0.4, False), ("танк", 0.1, True), ("лекарь", 0.6, False)]


async def prepare(name, delay, fail, started, cleaned):
    started.append(name)
    try:
        await asyncio.sleep(delay)
        if fail:
            raise RuntimeError(f"{name}: подготовка сорвана")
        return name
    finally:
        cleaned.append(name)


async def run_raid(members):
    started, cleaned = [], []
    tasks = []
    try:
        async with asyncio.TaskGroup() as group:
            for name, delay, fail in members:
                tasks.append(group.create_task(
                    prepare(name, delay, fail, started, cleaned)
                ))
    except* RuntimeError as errors:
        for error in errors.exceptions:
            print("Ошибка рейда:", error)

    
    if any(task.cancelled() or task.exception() is not None for task in tasks):
        result = None
    else:
        result = [task.result() for task in tasks]
    return result, started, cleaned


async def main():
    result, started, cleaned = await run_raid(members)
    print("Неудачный рейд:", result)
    print("Начали:", started)
    print("Очистка:", cleaned)

    success_members = [(name, delay, False) for name, delay, _ in members]
    result, started, cleaned = await run_raid(success_members)
    print("Успешный рейд:", result)
    print("Очистка:", cleaned)


if __name__ == "__main__":
    asyncio.run(main())
