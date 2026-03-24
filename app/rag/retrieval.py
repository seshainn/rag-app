from app.rag.embeddings import get_embedding

def retrieve(query, vector_store, k=3):
    q_emb = get_embedding(query)
    return vector_store.search(q_emb, k=k)