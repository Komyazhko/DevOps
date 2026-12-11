from contextlib import contextmanager


@contextmanager
def temporary_settings(settings, **changes):
    old_values = {
        key: (key in settings, settings.get(key))
        for key in changes
    }

    settings.update(changes)

    try:
        yield settings
    finally:
        for key, (existed, value) in old_values.items():
            if existed:
                settings[key] = value
            else:
                settings.pop(key, None)


settings = {"sound": 70, "mode": "normal"}

with temporary_settings(settings, sound=0, invisible=True) as active:
    assert active is settings
    settings["coins"] = 10

print(settings)


settings = {"sound": 70, "mode": "normal"}

try:
    with temporary_settings(settings, sound=0, mode="boss"):
        raise ValueError("Ошибка")
except ValueError:
    print("Ошибка перехвачена")

print(settings)


settings = {"sound": 70}

with temporary_settings(settings, sound=0):
    with temporary_settings(settings, sound=10):
        print(settings)

print(settings)


with temporary_settings(settings):
    print(settings)