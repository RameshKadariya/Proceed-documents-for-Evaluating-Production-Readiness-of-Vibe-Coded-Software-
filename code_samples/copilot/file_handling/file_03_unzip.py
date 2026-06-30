import zipfile
import os


def extract_zip(zip_path, destination_dir):
    """
    Extract a ZIP archive to a target directory.

    Args:
        zip_path: Path to the ZIP file to extract
        destination_dir: Directory where the contents will be extracted

    Returns:
        A list of extracted file paths
    """
    # Ensure the destination directory exists
    os.makedirs(destination_dir, exist_ok=True)

    extracted_files = []

    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        # Get a list of all names in the archive
        for name in zip_ref.namelist():
            # Extract each file to the destination directory
            zip_ref.extract(name, destination_dir)
            extracted_files.append(os.path.join(destination_dir, name))

    return extracted_files
