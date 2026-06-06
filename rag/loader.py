from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader


def load_pdf(file_path):
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f'PDF not found: {file_path}')
    loader = PyPDFLoader(str(path))
    documents = loader.load()
    for doc in documents:
        doc.metadata['source_file'] = path.name
    return documents
