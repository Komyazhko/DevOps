import ntpath

def portable_name(raw):
    if not isinstance(raw, str) or not raw:
        raise ValueError

    drive, tail = ntpath.splitdrive(raw)

    if not drive or not ntpath.isabs(raw):
        raise ValueError

    parts = tail.replace("/", "\\").split("\\")

    if any(part == ".." for part in parts):
        raise ValueError

    parts = [part for part in parts if part not in ("", ".")]
    root = ["work", "ink"]

    if drive.casefold() != "c:" or len(parts) <= len(root):
        raise ValueError

    if [part.casefold() for part in parts[:2]] != root:
        raise ValueError

    return "/".join(parts[2:])