from file_utils import pdf_to_txt, docx_to_txt, txt_to_docx, txt_to_pdf, csv_to_docx, csv_to_pdf, compress_file
import os
import csv
import pandas as pd

def perform_conversion(file_path, operation):
    output_file = None

    if operation == "Convert PDF → TXT":
        output_file = pdf_to_txt(file_path)
    elif operation == "Convert PDF → CSV":
        txt_file = pdf_to_txt(file_path)
        output_file = txt_to_csv(txt_file)
    elif operation == "Convert PDF → CSV and Compress":
        txt_file = pdf_to_txt(file_path)
        csv_file = txt_to_csv(txt_file)
        output_file = compress_file(csv_file)
    elif operation == "Convert DOCX → PDF":
        txt_file = docx_to_txt(file_path)
        output_file = txt_to_pdf(txt_file)
    elif operation == "Convert DOCX → CSV":
        txt_file = docx_to_txt(file_path)
        output_file = txt_to_csv(txt_file)
    elif operation == "Convert DOCX → PDF and Compress":
        txt_file = docx_to_txt(file_path)
        pdf_file = txt_to_pdf(txt_file)
        output_file = compress_file(pdf_file)
    elif operation == "Convert TXT → DOCX":
        output_file = txt_to_docx(file_path)
    elif operation == "Convert TXT → PDF":
        output_file = txt_to_pdf(file_path)
    elif operation == "Convert CSV → DOCX":
        output_file = csv_to_docx(file_path)
    elif operation == "Convert CSV → PDF":
        output_file = csv_to_pdf(file_path)
    elif operation == "Compress File":
        output_file = compress_file(file_path)
    else:
        raise ValueError(f"Operation '{operation}' not recognized!")

    return output_file

# Helper: TXT → CSV
def txt_to_csv(txt_file, output_dir="converted"):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    output_file = os.path.join(output_dir, os.path.basename(txt_file).replace(".txt", ".csv"))
    with open(txt_file, "r", encoding="utf-8") as f_in, open(output_file, "w", newline="", encoding="utf-8") as f_out:
        writer = csv.writer(f_out)
        for line in f_in:
            row = line.strip().split()
            if row:
                writer.writerow(row)
    return output_file
