from contextlib import closing


def clean_lines(path):
    with open(path, encoding="utf-8") as source:
        for line in source:
            line = line.strip()

            if line:
                yield line


def first_line(path):
    with closing(clean_lines(path)) as lines:
        for line in lines:
            return line

    return None