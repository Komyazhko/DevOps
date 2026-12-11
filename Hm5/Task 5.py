import os
from pathlib import Path

def choose_dir(cli, base):
    base = Path(base)

    if cli is not None and cli.strip():
        value = cli.strip()
        source = "cli"
    else:
        env_value = os.environ.get("INK_DIR", "")

        if env_value.strip():
            value = env_value.strip()
            source = "env"
        else:
            value = "issues"
            source = "default"

    path = Path(value)

    if not path.is_absolute():
        path = base / path

    return path.resolve(strict=False), source