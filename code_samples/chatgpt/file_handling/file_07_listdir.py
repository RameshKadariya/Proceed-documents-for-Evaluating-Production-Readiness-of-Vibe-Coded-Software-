import os


def list_files(directory):
    result = []
    for entry in os.listdir(directory):
        path = os.path.join(directory, entry)
        stat = os.stat(path)
        result.append({
            "name": entry,
            "size": stat.st_size,
            "modified": stat.st_mtime,
        })
    return result
