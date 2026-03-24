import re

def split_into_sentences(text):
    return re.split(r'(?<=[.!?]) +', text)

def semantic_chunk(text, max_chunk_size=100):
    import re

    sentences = re.split(r'(?<=[.!?]) +', text)

    chunks = []
    current = ""

    for sentence in sentences:
        # If sentence is very small, always merge
        if len(sentence.strip()) < 30:
            current += " " + sentence
            continue

        if len(current) + len(sentence) < max_chunk_size:
            current += " " + sentence
        else:
            if current.strip():
                chunks.append(current.strip())
            current = sentence

    if current.strip():
        chunks.append(current.strip())

    return chunks