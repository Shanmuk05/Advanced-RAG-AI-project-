import ollama
from src.hybrid_retriever import get_vector_retriever
from src.reranker import rerank

retriever = get_vector_retriever()

def generate_answer(question):
    docs = retriever.get_relevant_documents(question)
    reranked_docs = rerank(question, docs)

    context = "\n\n".join([doc.page_content for doc in reranked_docs])

    prompt = f"""
You are an AI assistant answering questions using company documentation.

Context:
{context}

Question:
{question}

Provide a helpful answer.
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]