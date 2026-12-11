
import os
import tempfile
from pathlib import Path
from contextlib import contextmanager

@contextmanager
def draft_report(path):
    path = Path(path)

    with tempfile.TemporaryDirectory(dir=path.parent) as temp_dir:
        draft_path = Path(temp_dir) / path.name

        with open(draft_path, "w", encoding="utf-8") as file:
            yield file

        os.replace(draft_path, path)

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("Старая версия\n")

with draft_report("report.txt") as file:
    file.write("Все драконы посчитаны.\n")
    draft_path = file.name

print("Файл закрыт:", file.closed)
print("Черновик существует:", os.path.exists(draft_path))

with open("report.txt", "r", encoding="utf-8") as file:
    print(file.read())

try:
    with draft_report("report.txt") as file:
        file.write("Только начало...")
        raise ValueError("Ошибка записи")

except ValueError:
    print("Ошибка перехвачена")

with open("report.txt", "r", encoding="utf-8") as file:
    print(file.read())

with draft_report("empty_report.txt") as file:
    pass

print("Пустой отчёт создан:", os.path.exists("empty_report.txt"))