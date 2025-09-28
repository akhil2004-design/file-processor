from pathlib import Path

ALLOWED_EXTENSIONS = ['pdf', 'txt', 'doc', 'docx', 'csv']

def validate_file(file_path):
    ext = get_file_extension(file_path)
    return ext in ALLOWED_EXTENSIONS

def get_file_extension(file_path):
    return Path(file_path).suffix.lower().replace('.', '')
