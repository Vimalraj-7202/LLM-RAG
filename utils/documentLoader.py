import os
from pypdf import PdfReader
from docx import Document

def load_document(file_path: str):
    extension = os.path.splitext(file_path)[1].lower()
    content = ""
    if extension == ".txt":
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
    elif extension == ".pdf":
        reader = PdfReader(file_path)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                content += page_text + "\n"
    elif extension == ".docx":
        doc = Document(file_path)
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                content += paragraph.text + "\n"
    else:
        raise ValueError("Unsupported file format")
    return {
        "content": content,
        "metadata": {
            "source": os.path.basename(file_path),
            "file_type": extension
        }
    }

def load_documents(file_paths: list):
    documents = []

    for file_path in file_paths:
        result = load_document(file_path)
        documents.append(result)

    return documents