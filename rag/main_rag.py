from functools import lru_cache
from pathlib import Path
from django.conf import settings
from .loader import load_pdf
from .splitter import split_documents
from .vectorstore import create_vectorstore
from .qa_chain import build_qa_chain
from .prompt import build_query_with_employee


@lru_cache(maxsize=1)
def get_vectorstore():
    pdf_path = Path(settings.BASE_DIR) / 'data' / 'leave.pdf'
    documents = load_pdf(pdf_path)
    chunks = split_documents(documents)
    return create_vectorstore(chunks)


def answer_leave_question(employee, question):
    vectorstore = get_vectorstore()
    qa_chain = build_qa_chain(vectorstore, employee)
    personalized_query = build_query_with_employee(employee, question)
    response = qa_chain.invoke({'query': personalized_query})
    return response.get('result', 'No answer generated.')
