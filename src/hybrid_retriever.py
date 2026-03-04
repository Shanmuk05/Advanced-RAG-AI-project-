from langchain.vectorstores import Chroma
from src.embeddings import get_embedding_model

def get_vector_retriever():
    embeddings = get_embedding_model()

    vectordb = Chroma(
        persist_directory="vector_db",
        embedding_function=embeddings
    )

    retriever = vectordb.as_retriever(search_kwargs={"k":4})
    return retriever