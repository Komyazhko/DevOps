
import io
from pathlib import Path
from contextlib import contextmanager, nullcontext

with open("events.txt", "w", encoding="utf-8") as file:
    file.write("")

@contextmanager
def event_log(target):
    if isinstance(target, (str, Path)):
        manager = open(target, "a", encoding="utf-8")
    else:
        manager = nullcontext(target)

    with manager as stream:
        yield stream

def write_event(target, message):
    with event_log(target) as stream:
        stream.write(message + "\n")

write_event("events.txt", "Кот вошёл в чат")
write_event("events.txt", "Кот вышел из чата")

buffer = io.StringIO()

write_event(buffer, "Кот вошёл в чат")

assert not buffer.closed
assert buffer.getvalue() == "Кот вошёл в чат\n"

print(buffer.getvalue())

file = None

try:
    with event_log("events.txt") as stream:
        file = stream
        raise ValueError("Ошибка записи")

except ValueError:
    print("Ошибка перехвачена")

print("Файл закрыт:", file.closed)

buffer = io.StringIO()

try:
    with event_log(buffer) as stream:
        raise ValueError("Ошибка записи")

except ValueError:
    print("Ошибка перехвачена")

print("Поток закрыт:", buffer.closed)