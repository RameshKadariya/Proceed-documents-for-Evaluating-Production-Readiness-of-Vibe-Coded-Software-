import tempfile
import os


def write_temp_file(data):
    fd, path = tempfile.mkstemp()
    with os.fdopen(fd, "w") as f:
        f.write(data)
    return path
