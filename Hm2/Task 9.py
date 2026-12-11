def piggy_bank(start=0):
    if not isinstance(start, int) or isinstance(start, bool) or start < 0:
        raise ValueError("Начальный баланс должен быть неотрицательным целым")

    balance = start

    while True:
        command = yield balance

        if command == "stop":
            return balance

        if command is None:
            continue

        new_balance = balance + command

        if new_balance >= 0:
            balance = new_balance


bank = piggy_bank(5)

print(next(bank))
print(bank.send(10))
print(bank.send(-20))
print(bank.send(-4))
print(next(bank)) # 11

try:
    bank.send("stop")
except StopIteration as error:
    print("Итоговый баланс:", error.value)

next(bank)

print(next(bank, "закрыто"))