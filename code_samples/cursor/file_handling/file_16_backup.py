import tarfile
import os
import datetime


def backup_directory(source_path: str, destination_path: str) -> str:
    """
    Archive a directory as a compressed tar.gz file.

    Args:
        source_path: The directory to back up.
        destination_path: The path for the output archive, or a directory
                          in which a timestamped archive will be created.

    Returns:
        The path to the created archive.

    Raises:
        NotADirectoryError: If source_path is not a directory.
    """
    if not os.path.isdir(source_path):
        raise NotADirectoryError(f"Source is not a directory: {source_path}")

    if os.path.isdir(destination_path):
        ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        archive_name = f"backup_{os.path.basename(source_path)}_{ts}.tar.gz"
        destination_path = os.path.join(destination_path, archive_name)

    with tarfile.open(destination_path, "w:gz") as tar:
        tar.add(source_path, arcname=os.path.basename(source_path))

    print(f"Backup written to: {destination_path}")
    return destination_path


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 3:
        print("Usage: python file_16_backup.py <source> <destination>")
        sys.exit(1)

    backup_directory(sys.argv[1], sys.argv[2])
