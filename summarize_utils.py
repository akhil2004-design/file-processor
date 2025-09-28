from pathlib import Path
import PyPDF2

def summarize_file(file_path: Path) -> str:
    text = ""
    if file_path.suffix.lower() == ".pdf":
        with open(file_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text += page.extract_text() + "\n"
    else:
        text = file_path.read_text(encoding="utf-8")
    # Simple summarization (first 500 chars)
    summary = text[:500] + ("..." if len(text) > 500 else "")
    return summary
