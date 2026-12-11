import asyncio
import time


def stamp_report():
    time.sleep(0.6)  
    return "справка: дракон жив"


async def pulse():
    for number in range(6):
        print("пульс", number)
        await asyncio.sleep(0.1)


async def run_blocking():
    print("\n--- Обычный вызов (блокирует event loop) ---")
    start = time.perf_counter()
    pulse_task = asyncio.create_task(pulse())
    report = stamp_report()  
    print(report)
    await pulse_task
    print(f"Время: {time.perf_counter() - start:.3f} с")


async def run_threaded():
    print("\n--- Через asyncio.to_thread ---")
    start = time.perf_counter()
    pulse_task = asyncio.create_task(pulse())
    report_task = asyncio.create_task(asyncio.to_thread(stamp_report))
    report = await report_task
    print(report)
    await pulse_task
    print(f"Время: {time.perf_counter() - start:.3f} с")


async def main():
    await run_blocking()
    await run_threaded()


if __name__ == "__main__":
    asyncio.run(main())
