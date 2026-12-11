import asyncio

scenarios = {
    "сундук": ["temporary", "temporary", "ok"],
    "замок": ["forbidden"],
    "мост": ["temporary", "temporary", "temporary"],
    "сразу": ["ok"],
}
attempt_log = {}


async def request(name, attempt):
    await asyncio.sleep(0.03)
    answers = scenarios[name]
    answer = answers[min(attempt - 1, len(answers) - 1)]
    if answer == "ok":
        return "добыча: " + name
    if answer == "temporary":
        raise ConnectionError(f"{name}: временная ошибка, попытка {attempt}")
    if answer == "forbidden":
        raise PermissionError(f"{name}: доступ запрещён")
    raise ValueError(f"Неизвестный ответ: {answer}")


async def retry(name, attempts=3, base_delay=0.05):
    if attempts < 1:
        raise ValueError("attempts должен быть не меньше 1")
    attempt_log[name] = []

    for attempt in range(1, attempts + 1):
        attempt_log[name].append(attempt)
        try:
            return await request(name, attempt)
        except ConnectionError:
            if attempt == attempts:
                raise
            await asyncio.sleep(base_delay * (2 ** (attempt - 1)))


async def main():
    for name in ("сундук", "замок", "мост", "сразу"):
        try:
            print(name, "->", await retry(name))
        except (ConnectionError, PermissionError) as exc:
            print(name, "->", type(exc).__name__, exc)
        print("Журнал:", attempt_log.get(name))


if __name__ == "__main__":
    asyncio.run(main())