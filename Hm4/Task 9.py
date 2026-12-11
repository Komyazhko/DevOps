import asyncio
from contextlib import asynccontextmanager


@asynccontextmanager
async def portal(log):
    await asyncio.sleep(0)

    gate = {"open": True}
    log.append("open")

    try:
        yield gate
    finally:
        await asyncio.sleep(0)
        gate["open"] = False
        log.append("close")


async def visitor(log, ready):
    async with portal(log) as gate:
        assert gate["open"]
        log.append("work")
        ready.set()
        await asyncio.Event().wait()


async def main():
    log = []
    gate = None

    async with portal(log) as gate_object:
        gate = gate_object
        log.append("work")

    print("Обычный выход:", log)
    print("Портал открыт:", gate["open"])

    log = []

    try:
        async with portal(log) as gate:
            log.append("work")
            raise ValueError("Ошибка")
    except ValueError:
        print("ValueError перехвачена")

    print("Выход с ошибкой:", log)
    print("Портал открыт:", gate["open"])

    log = []
    ready = asyncio.Event()

    task = asyncio.create_task(visitor(log, ready))

    await ready.wait()

    task.cancel()

    try:
        await task
    except asyncio.CancelledError:
        print("Задача отменена")

    print("Журнал:", log)
    print("Портал открыт:", log[-1] != "close")
    print("Задача отменена:", task.cancelled())

    log1 = []
    log2 = []
    ready1 = asyncio.Event()
    ready2 = asyncio.Event()

    task1 = asyncio.create_task(visitor(log1, ready1))
    task2 = asyncio.create_task(visitor(log2, ready2))

    await ready1.wait()
    await ready2.wait()

    task1.cancel()

    try:
        await task1
    except asyncio.CancelledError:
        pass

    print("Первый портал:", log1)
    print("Второй портал:", log2)

    task2.cancel()

    try:
        await task2
    except asyncio.CancelledError:
        pass

    print("Второй портал после завершения:", log2)


asyncio.run(main())