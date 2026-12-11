import os
import tempfile

def publish(target, text):
    target = os.fspath(target)
    directory = os.path.dirname(os.path.abspath(target))
    temporary = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="",
            dir=directory,
            delete=False
        ) as file:
            temporary = file.name
            file.write(text)

        os.replace(temporary, target)
        temporary = None

    finally:
        if temporary is not None:
            try:
                os.unlink(temporary)
            except FileNotFoundError:
                pass