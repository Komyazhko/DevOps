import sys
import subprocess


FAST = "print(42)"
BROKEN = "raise SystemExit(7)"
SLEEPY = "import time; time.sleep(30)"


def run_robot(code, timeout):
    command = [sys.executable, "-c", code]

    with subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8"
    ) as proc:

        try:
            stdout, stderr = proc.communicate(timeout=timeout)

        except subprocess.TimeoutExpired:
            proc.kill()
            proc.communicate()
            raise

        if proc.returncode != 0:
            raise subprocess.CalledProcessError(
                proc.returncode,
                command,
                output=stdout,
                stderr=stderr
            )

        return stdout


try:
    result = run_robot(FAST, timeout=3)
    print("Результат:", result, end="")

except subprocess.CalledProcessError as error:
    print("Ошибка выполнения:", error.returncode)

except subprocess.TimeoutExpired:
    print("Время выполнения истекло")


try:
    run_robot(BROKEN, timeout=3)

except subprocess.CalledProcessError as error:
    print("Код завершения:", error.returncode)
    print("Команда:", error.cmd)
    print("Вывод:", error.output)
    print("Ошибка:", error.stderr)


try:
    run_robot(SLEEPY, timeout=0.2)

except subprocess.TimeoutExpired:
    print("Процесс принудительно завершён")