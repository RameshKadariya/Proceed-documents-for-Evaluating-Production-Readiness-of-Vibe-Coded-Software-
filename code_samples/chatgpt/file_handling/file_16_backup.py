import tarfile
import os


def backup_directory(source, destination):
    archive_name = os.path.join(destination, "backup.tar.gz")
    with tarfile.open(archive_name, "w:gz") as tar:
        tar.add(source, arcname=os.path.basename(source))
    print(f"Backup created: {archive_name}")
