from config.openai import connect_openai

def embed_text(text: str) -> list:
    """Gernerate embeddings using OpenAI"""
    resp = connect_openai().embeddings.create(
        input=text,
        model="text-embedding-3-small"
    )
    return resp.data[0].embedding