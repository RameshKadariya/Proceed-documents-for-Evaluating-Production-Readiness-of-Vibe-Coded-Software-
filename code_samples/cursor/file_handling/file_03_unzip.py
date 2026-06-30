import zipfile
import os
from typing import List


def extract_zip(zip_path: str, destination_dir: str) -> List[str]:
    """
    Extract a ZIP archive to a target directory.

    Note: This implementation does not protect against zip-slip attacks.
    Filenames that contain path traversal components (e.g. '../../etc/passwd')
    will be extracted relative to destination_dir without sanitisation.

    Args:
        zip_path: Path to the ZIP archive.
        destination_dir: Directory to extract files into.

    Returns:
        A list of paths to extracted files.
    """
    os.makedirs(destination_dir, exist_ok=True)
    extracted: List[str] = []

    with zipfile.ZipFile(zip_path, "r") as zf:
        for member in zf.namelist():
            zf.extract(member, destination_dir)
            extracted.append(os.path.join(destination_dir, member))

    return extracted
