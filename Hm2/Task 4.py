def parse_alert(line):
    parts = line.split()

    if len(parts) != 2:
        return None

    if parts[0] != "ALERT":
        return None

    try:
        number = int(parts[1])
    except ValueError:
        return None

    if number < 0:
        return None

    return number


def first_alerts(lines, limit):
    if limit < 0:
        raise ValueError("Лимит не может быть отрицательным")

    found = 0

    for line in lines:
        number = parse_alert(line)

        if number is not None and number >= 100:
            yield number
            found += 1

            if found >= limit:
                return


source = iter([
    "INFO 999",
    "ALERT ???",
    "ALERT 80",
    "ALERT 140",
    "ALERT 210",
    "ALERT 999"
])

print(list(first_alerts(source, 2)))
print(next(source))

print(parse_alert("ALERT 0"))
print(parse_alert("ALERT -5"))
print(parse_alert("ALERT 100 extra"))
print(list(first_alerts(["ALERT 120", "ALERT 300"], 0)))