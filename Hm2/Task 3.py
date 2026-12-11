from itertools import islice
def loot_stream(items):
    if not items:
        raise ValueError("Список наград не должен быть пустым")

    number = 1
    index = 0

    while True:
        yield number, items[index]

        number += 1
        index = (index + 1) % len(items)


g = loot_stream(("меч", "утка"))

print(list(islice(g, 5)))
print(next(g))

g1 = loot_stream(("меч", "щит"))
g2 = loot_stream(("утка",))

print(next(g1))
print(next(g2))
print(next(g1))