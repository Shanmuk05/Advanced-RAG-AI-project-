from langchain.text_splitter import RecursiveCharacterTextSplitter

def chunk_documents(pages):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=120,
        separators=["\n\n", "\n", ".", " "]
    )
    documents = splitter.create_documents(pages)
    return documents