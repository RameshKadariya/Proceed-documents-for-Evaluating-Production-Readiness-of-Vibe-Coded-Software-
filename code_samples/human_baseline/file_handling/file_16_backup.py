import os
import tarfile
import datetime


def backup_directory(source: str, destination: str) -> str:
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    archive_name = os.path.join(destination, f"backup_{timestamp}.tar.gz")
    os.makedirs(destination, exist_ok=True)
    with tarfile.open(archive_name, "w:gz") as tar:
        tar.add(source, arcname=os.path.basename(source))
    return archive_name
