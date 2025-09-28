import os
import zipfile
import py7zr
from pathlib import Path

# ---------------- Normal ZIP Compression ----------------
def compress_normal(file_path, output_folder="compressed"):
    os.makedirs(output_folder, exist_ok=True)
    file_path = Path(file_path)
    zip_path = Path(output_folder) / f"{file_path.stem}_normal.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        zipf.write(file_path, arcname=file_path.name)
    return zip_path

# ---------------- Ultra 7z Compression ----------------
import py7zr
import os

def compress_7z(input_file, output_file):
    """
    Compress a file into .7z format with maximum compression.
    This fix removes the unsupported 'compression_level' argument.
    """
    # Use LZMA2 with preset=9 for ultra compression (works in all py7zr versions)
    filters = [{"id": py7zr.FILTER_LZMA2, "preset": 9}]
    with py7zr.SevenZipFile(output_file, 'w', filters=filters) as archive:
        archive.write(input_file, arcname=os.path.basename(input_file))
