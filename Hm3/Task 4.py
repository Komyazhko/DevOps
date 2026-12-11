import asyncio

services = [
    ("сайт", 0.05, "ok"),
    ("оракул", 1.00, "ok"),
    ("почта", 0.03, "error"),
]


async def probe(name, delay, mode):
    await asyncio.sleep(delay)
    if mode == "ok":
        return "pong"
    if mode == "error":
        raise ConnectionError(f"{name}: соединение недоступно")
    raise ValueError(f"Неизвестный режим: {mode}")


async def check_one(service, timeout=0.2):
    name, delay, mode = service
    try:
        async with asyncio.timeout(timeout):
            await probe(name, delay, mode)
        return name, "OK"
    except TimeoutError:
        return name, "TIMEOUT"
    except ConnectionError:
        return name, "ERROR"


async def audit(services, timeout=0.2):
    tasks = [
        asyncio.create_task(check_one(service, timeout))
        for service in services
    ]
    if not tasks:
        return []
    return await asyncio.gather(*tasks)


async def main():
    print(await audit(services))
    print(await audit([], timeout=0.2))


if __name__ == "__main__":
    asyncio.run(main())
