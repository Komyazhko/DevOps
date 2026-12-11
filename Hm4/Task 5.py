
from contextlib import ExitStack

def merge_scrolls(paths, destination):
    with ExitStack() as stack:
        files = [
            stack.enter_context(open(path, "r", encoding="utf-8"))
            for path in paths
        ]

        output = stack.enter_context(
            open(destination, "w", encoding="utf-8")
        )

        for file in files:
            output.write(file.read())

with open("a.txt", "w", encoding="utf-8") as file:
    file.write("Меч +1\n")

with open("b.txt", "w", encoding="utf-8") as file:
    file.write("Печенье +2\n")

with open("all.txt", "w", encoding="utf-8") as file:
    file.write("Вчерашняя сводка\n")

merge_scrolls(["a.txt", "b.txt"], "all.txt")

with open("all.txt", "r", encoding="utf-8") as file:
    print(file.read())

merge_scrolls([], "all.txt")

with open("all.txt", "r", encoding="utf-8") as file:
    print(file.read())