from langchain_community.vectorstores import FAISS
from .embedding import get_embedding_model


def create_vectorstore(chunks):
    embeddings = get_embedding_model()
    return FAISS.from_documents(chunks, embeddings)
