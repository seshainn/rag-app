from google import genai
from google.genai import types

# GEMINI_API_KEY is auto picked up from .env
client = genai.Client()


def get_embedding(text: str):
    """
    Generate embedding using Gemini (google-genai SDK)
    """
    response = client.models.embed_content(
        model="gemini-embedding-001",  # latest stable embedding model
        contents=text,
        config=types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT")
    )

    return response.embeddings[0].values