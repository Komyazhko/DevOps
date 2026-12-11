import os
import stat
import zipfile

def pack(src, target):
    root = os.fspath(src)
    root_stat = os.stat(root)

    if not stat.S_ISDIR(root_stat.st_mode):
        raise NotADirectoryError(root)

    names = []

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
                    names.append((relative, path))

    names.sort(key=lambda item: item[0])

    with zipfile.ZipFile(
        target,
        "w",
        compression=zipfile.ZIP_DEFLATED
    ) as archive:
        for relative, path in names:
            archive.write(path, arcname=relative)

    return [relative for relative, _ in names]