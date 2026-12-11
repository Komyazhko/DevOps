def loot_report(items):
    count = 0
    total = 0

    for item in items:
        total += item
        count += 1
    return count, total


print(loot_report(iter([5, 10, 20])))
print(loot_report(x * 2 for x in range(3)))
print(loot_report(iter([])))
print(loot_report(iter([0, 0, 0])))
print(loot_report(iter([42])))