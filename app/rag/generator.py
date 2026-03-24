from google import genai
import os
from app.utils.logger import logger

# Initialize client
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))


def generate_stream(query: str, context_chunks: list[str]):
    """
    Generate streaming response using Gemini (google-genai)
    """
    context = "\n".join(context_chunks)

    prompt = f"""
            You are a helpful assistant.

            Answer ONLY using the context below.
            If the answer is not present, say "I don't know".

            Context:
            {context}

            Question:
            {query}
        """

    try:
        stream = client.models.generate_content_stream(
            model="gemini-3-flash-preview",
            contents=prompt
        )

        #partial = ""

        for chunk in stream:
            if chunk.text:
                #partial += chunk.text
                #yield partial
                yield chunk.text

    except Exception as e:
        logger.error(f"Generation error: {e}")
        yield "Sorry, something went wrong."