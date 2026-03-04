from langchain.vectorstores import Chroma

def create_vector_db(documents, embeddings):
    vectordb = Chroma.from_documents(
        documents,
        embeddings,
        persist_directory="vector_db"
    )
    vectordb.persist()
    return vectordb