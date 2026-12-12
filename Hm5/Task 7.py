import os
import subprocess
import sys
import tempfile
from pathlib import Path

def log_run(cmd, log_path, timeout=2):
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUTF8"] = "1"

    with open(log_path, "wb") as log:
        result = subprocess.run(
            cmd,
            stdout=log,
            stderr=subprocess.STDOUT,
            timeout=timeout,
            shell=False,
            check=False,
            env=env
        )

    return result.returncode

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        log_path = Path(temp) / "ink.log"

        py = [sys.executable, "-c"]

        code = (
            "import sys; "
            "print('GO', flush=True); "
            "print('END', file=sys.stderr)"
        )

        result = log_run(py + [code], log_path)

        print(result)
        assert result == 0

        lines = log_path.read_text(encoding="utf-8").splitlines()

        print(lines)
        assert lines == ["GO", "END"]

        code = "raise SystemExit(5)"

        result = log_run(py + [code], log_path)

        print(result)
        assert result == 5
