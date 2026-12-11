def totals(path):
    result = {}

    with open(path, "r", encoding="utf-8") as file:
        for number, line in enumerate(file, 1):
            value = line.strip()

            if not value or value.startswith("#"):
                continue

            parts = value.split(";")

            if len(parts) != 2:
                raise ValueError(f"строка {number}")

            name, amount = (part.strip() for part in parts)

            if not name:
                raise ValueError(f"строка {number}")

            try:
                amount = int(amount)
            except ValueError:
                raise ValueError(f"строка {number}") from None

            result[name] = result.get(name, 0) + amount

    return result