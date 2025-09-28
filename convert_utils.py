from pathlib import Path
import csv
from docx import Document
from fpdf import FPDF
import PyPDF2
import pandas as pd

# ---------------- PDF ----------------
def pdf_to_txt(pdf_path: Path) -> Path:
    text = ""
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    txt_path = pdf_path.with_suffix(".txt")
    txt_path.write_text(text, encoding="utf-8")
    return txt_path

def pdf_to_csv(pdf_path: Path) -> Path:
    text = ""
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    lines = text.splitlines()
    csv_path = pdf_path.with_suffix(".csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for line in lines:
            writer.writerow([line])
    return csv_path

# ---------------- DOCX ----------------
def docx_to_txt(docx_path: Path) -> Path:
    doc = Document(docx_path)
    text = "\n".join([p.text for p in doc.paragraphs])
    txt_path = docx_path.with_suffix(".txt")
    txt_path.write_text(text, encoding="utf-8")
    return txt_path

def docx_to_pdf(docx_path: Path) -> Path:
    text = docx_to_txt(docx_path).read_text()
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", size=12)
    for line in text.splitlines():
        pdf.cell(0, 10, txt=line, ln=1)
    pdf_path = docx_path.with_suffix(".pdf")
    pdf.output(pdf_path)
    return pdf_path

def docx_to_csv(docx_path: Path) -> Path:
    text = docx_to_txt(docx_path).read_text()
    csv_path = docx_path.with_suffix(".csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for line in text.splitlines():
            writer.writerow([line])
    return csv_path

# ---------------- DOC ----------------
def doc_to_txt(doc_path: Path) -> Path:
    return docx_to_txt(doc_path)  # treat as docx (requires python-docx)

def doc_to_pdf(doc_path: Path) -> Path:
    return docx_to_pdf(doc_path)

def doc_to_csv(doc_path: Path) -> Path:
    return docx_to_csv(doc_path)

# ---------------- TXT ----------------
def text_to_pdf(txt_path: Path) -> Path:
    text = txt_path.read_text(encoding="utf-8")
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", size=12)
    for line in text.splitlines():
        pdf.cell(0, 10, txt=line, ln=1)
    pdf_path = txt_path.with_suffix(".pdf")
    pdf.output(pdf_path)
    return pdf_path

def text_to_csv(txt_path: Path) -> Path:
    lines = txt_path.read_text(encoding="utf-8").splitlines()
    csv_path = txt_path.with_suffix(".csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for line in lines:
            writer.writerow([line])
    return csv_path

# ---------------- CSV ----------------
def csv_to_txt(csv_path: Path) -> Path:
    df = pd.read_csv(csv_path)
    txt_path = csv_path.with_suffix(".txt")
    txt_path.write_text(df.to_string(index=False), encoding="utf-8")
    return txt_path

def csv_to_pdf(csv_path: Path) -> Path:
    df = pd.read_csv(csv_path)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", size=12)
    for i, row in df.iterrows():
        pdf.cell(0, 10, txt=str(row.to_list()), ln=1)
    pdf_path = csv_path.with_suffix(".pdf")
    pdf.output(pdf_path)
    return pdf_path
