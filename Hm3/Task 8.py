import asyncio


class TicketOffice:
    def __init__(self, tickets):
        if not isinstance(tickets, int) or tickets < 0:
            raise ValueError("tickets должен быть целым неотрицательным числом")
        self.tickets = tickets
        self.lock = asyncio.Lock()

    async def buy(self):
        async with self.lock:
            if self.tickets == 0:
                return False
            await asyncio.sleep(0)  
            self.tickets -= 1
            return True


async def broken_demo():
    global tickets
    tickets = 1

    async def buy_broken():
        global tickets
        if tickets == 0:
            return False
        await asyncio.sleep(0)
        tickets -= 1
        return True

    print("Сломанная касса:", await asyncio.gather(buy_broken(), buy_broken()))
    print("Остаток сломанной кассы:", tickets)


async def main():
    await broken_demo()
    office = TicketOffice(5)
    results = await asyncio.gather(*(office.buy() for _ in range(20)))
    print("Успешных покупок:", sum(results))
    print("Остаток:", office.tickets)

    empty_office = TicketOffice(0)
    print("Покупка при нуле билетов:", await empty_office.buy())


if __name__ == "__main__":
    asyncio.run(main())
