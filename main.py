import streamlit as st
import os
from pathlib import Path

from convert_utils import (
    pdf_to_txt, pdf_to_csv,
    docx_to_txt, docx_to_pdf, docx_to_csv,
    doc_to_txt, doc_to_pdf, doc_to_csv,
    text_to_pdf, text_to_csv,
    csv_to_pdf, csv_to_txt
)
from compression_utils import compress_normal, compress_7z
from graph_utils import plot_graph_from_csv
from summarize_utils import summarize_file

st.set_page_config(page_title="Smart File Processor", layout="wide")

st.title("📁 Smart File Processor")
uploaded_file = st.file_uploader(
    "Upload your file here",
    type=["pdf", "csv", "docx", "doc", "txt"],
    accept_multiple_files=False
)

if uploaded_file:
    file_path = Path("temp") / uploaded_file.name
    file_path.parent.mkdir(exist_ok=True)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success(f"✅ File uploaded: {uploaded_file.name}")

    file_ext = file_path.suffix.lower()

    operation = st.selectbox("Choose operation", [
        "File Conversion", "Compress File", "Plot Graph", "Summarize File"
    ])

    if operation == "File Conversion":
        target_format = st.selectbox("Convert to", ["txt", "csv", "pdf"])
        output_path = None

        try:
            if file_ext == ".pdf":
                if target_format == "txt":
                    output_path = pdf_to_txt(file_path)
                elif target_format == "csv":
                    output_path = pdf_to_csv(file_path)
                elif target_format == "pdf":
                    st.info("File is already PDF!")
            elif file_ext in [".docx"]:
                if target_format == "txt":
                    output_path = docx_to_txt(file_path)
                elif target_format == "pdf":
                    output_path = docx_to_pdf(file_path)
                elif target_format == "csv":
                    output_path = docx_to_csv(file_path)
            elif file_ext in [".doc"]:
                if target_format == "txt":
                    output_path = doc_to_txt(file_path)
                elif target_format == "pdf":
                    output_path = doc_to_pdf(file_path)
                elif target_format == "csv":
                    output_path = doc_to_csv(file_path)
            elif file_ext == ".txt":
                if target_format == "pdf":
                    output_path = text_to_pdf(file_path)
                elif target_format == "csv":
                    output_path = text_to_csv(file_path)
            elif file_ext == ".csv":
                if target_format == "pdf":
                    output_path = csv_to_pdf(file_path)
                elif target_format == "txt":
                    output_path = csv_to_txt(file_path)

            if output_path:
                st.success(f"✅ File converted to {target_format.upper()} successfully!")
                with open(output_path, "rb") as f:
                    st.download_button(
                        f"Download {output_path.name}", f.read(), file_name=output_path.name
                    )
        except Exception as e:
            st.error(f"❌ Conversion failed: {e}")

    elif operation == "Compress File":
        method = st.selectbox("Compression Options", ["Normal (ZIP)", "Ultra (7z)"])
        try:
            if method == "Normal (ZIP)":
                zip_path = compress_normal(file_path)
            elif method == "Ultra (7z)":
            # Define output file path for 7z
                output_7z = file_path.with_suffix(".7z")
                zip_path = compress_7z(file_path, output_7z)  # pass output_file

            with open(zip_path, "rb") as f:
                st.download_button("Download", f.read(), file_name=zip_path.name)

            st.success(f"✅ File compressed ({zip_path.suffix.upper()})!")

        except Exception as e:
            st.error(f"❌ Compression failed: {e}")

    elif operation == "Plot Graph":
        if file_ext != ".csv":
            st.warning("Graph plotting requires CSV files!")
        else:
            try:
                st.pyplot(plot_graph_from_csv(file_path))
            except Exception as e:
                st.error(f"❌ Graph plotting failed: {e}")

    elif operation == "Summarize File":
        try:
            summary_text = summarize_file(file_path)
            st.text_area("Summary", summary_text, height=300)
        except Exception as e:
            st.error(f"❌ Summarization failed: {e}")
