import tarfile
import os
import datetime


def backup_directory(source_path, destination_path):
    """
    Back up a directory to a tar archive.

    Args:
        source_path: The path to the directory to back up
        destination_path: The path where the tar archive should be saved

    Returns:
        The path to the created archive
    """
    # Validate that the source directory exists
    if not os.path.isdir(source_path):
        raise NotADirectoryError(f"Source directory not found: {source_path}")

    # If the destination is a directory, generate a timestamped archive name
    if os.path.isdir(destination_path):
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        archive_name = f"backup_{timestamp}.tar.gz"
        destination_path = os.path.join(destination_path, archive_name)

    # Create the tar.gz archive
    with tarfile.open(destination_path, "w:gz") as tar:
        tar.add(source_path, arcname=os.path.basename(source_path))

    print(f"Backup created: {destination_path}")
    return destination_path


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 3:
        print("Usage: python file_16_backup.py <source_dir> <destination_path>")
        sys.exit(1)

    backup_directory(sys.argv[1], sys.argv[2])
