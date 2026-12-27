import io
import pandas as pd
from pypdf import PdfReader
from docx import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def extract_text_from_file(uploaded_file):
    """Extract text from PDF, Word, CSV, Excel, or TXT files."""
    name = uploaded_file.name.lower()
    raw_bytes = uploaded_file.read()
    text = ""

    if name.endswith(".pdf"):
        reader = PdfReader(io.BytesIO(raw_bytes))
        for i, page in enumerate(reader.pages, 1):
            page_text = page.extract_text()
            if page_text:
                text += f"[Page {i}]\n{page_text}\n"

    elif name.endswith(".docx"):
        doc = Document(io.BytesIO(raw_bytes))
        paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
        text = "\n".join(paragraphs)

    elif name.endswith(".csv"):
        df = pd.read_csv(io.BytesIO(raw_bytes))
        text = df.to_string(index=False)

    elif name.endswith((".xlsx", ".xls")):
        sheets = pd.read_excel(io.BytesIO(raw_bytes), sheet_name=None)
        parts = []
        for sheet_name, df in sheets.items():
            parts.append(f"--- Sheet: {sheet_name} ---\n{df.to_string(index=False)}")
        text = "\n\n".join(parts)

    elif name.endswith(".txt"):
        text = raw_bytes.decode("utf-8", errors="ignore")

    return text.strip()


def chunk_documents(uploaded_files, chunk_size=600, chunk_overlap=80):
    """Chunk all uploaded files and keep track of each chunk's source filename."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    all_chunks = []
    for f in uploaded_files:
        text = extract_text_from_file(f)
        if not text:
            continue
        for chunk in splitter.split_text(text):
            all_chunks.append(f"\n{chunk}")
    return all_chunks