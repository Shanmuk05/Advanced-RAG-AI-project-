from sentence_transformers import CrossEncoder

model = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

def rerank(question, docs):
    pairs = [(question, doc.page_content) for doc in docs]
    scores = model.predict(pairs)

    scored_docs = list(zip(scores, docs))
    scored_docs.sort(reverse=True, key=lambda x: x[0])

    top_docs = [doc for _, doc in scored_docs[:3]]
    return top_docs