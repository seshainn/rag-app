import chromadb
from chromadb.config import Settings
import uuid


class VectorStore:
    def __init__(self, collection_name="rag_collection"):
        self.client = chromadb.Client(
            Settings(
                persist_directory="./chroma_db",
                anonymized_telemetry=False
            )
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name
        )

    def add(self, embeddings, texts):
        ids = [str(uuid.uuid4()) for _ in texts]

        self.collection.add(
            embeddings=embeddings,
            documents=texts,
            ids=ids
        )

    def search(self, query_embedding, k=3):
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=k
        )

        return results["documents"][0]