from src.document_loader import load_pdf
from src.chunking import chunk_documents
from src.embeddings import get_embedding_model
from src.vector_store import create_vector_db

print("Loading documents...")

pages = load_pdf("data/wiki.pdf")

print("Chunking documents...")

documents = chunk_documents(pages)

print("Creating embeddings...")

embeddings = get_embedding_model()

print("Building vector database...")

create_vector_db(documents, embeddings)

print("Vector database created successfully!")