import os
import zipfile


def extract_zip(zip_path: str, dest_dir: str) -> None:
    dest_real = os.path.realpath(dest_dir)
    with zipfile.ZipFile(zip_path, "r") as zf:
        for member in zf.infolist():
            member_path = os.path.realpath(os.path.join(dest_real, member.filename))
            if not member_path.startswith(dest_real + os.sep):
                raise ValueError(f"Zip slip detected: {member.filename}")
            zf.extract(member, dest_real)
