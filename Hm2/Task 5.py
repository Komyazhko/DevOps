from itertools import islice


def batches(items, size):
    if size <= 0:
        raise ValueError("Размер партии должен быть положительным")

    iterator = iter(items)

    while True:
        batch = tuple(islice(iterator, size))

        if not batch:
            return

        yield batch


print(list(batches(iter([1, 2, 3, 4, 5]), 2)))
print(list(batches([None, 0, None], 2)))
print(list(batches([], 3)))
print(list(batches([7, 8, 9, 10], 2)))
print(list(batches([42], 1)))