import os
import stat

def by_section(root):
    root_stat = os.stat(root)

    if not stat.S_ISDIR(root_stat.st_mode):
        raise NotADirectoryError(root)

    result = {}

    def raise_error(error):
        raise error

    for current, dirs, files in os.walk(
        root,
        topdown=True,
        followlinks=False,
        onerror=raise_error
    ):
        dirs[:] = [
            name for name in dirs
            if name != "sketches"
            and not os.path.islink(os.path.join(current, name))
        ]

        for name in files:
            path = os.path.join(current, name)

            if name.lower().endswith(".page") and not os.path.islink(path):
                if stat.S_ISREG(os.stat(path, follow_symlinks=False).st_mode):
                    relative = os.path.relpath(path, root).replace(os.sep, "/")
                    first = relative.split("/", 1)[0]
                    key = first if "/" in relative else "."

                    result[key] = result.get(key, 0) + 1

    return result