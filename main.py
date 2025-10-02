import os
from openai import OpenAI
from pinecone import Pinecone, ServerlessSpec

from config.pinecone import create_index
from rag.pineconde_rag import generate_answer, upsert_documents
from services.embed_service import embed_text


# Create Index on Pinecone, if not exist
create_index()
# ========= DEMO =========
if __name__ == "__main__":
    # Index some documents
    documentos = [
        "The International Space Station was launched in 1998.",
        "The deepest ocean in the world is the Pacific Ocean.",
        "Albert Einstein developed the theory of relativity.",
        "The Eiffel Tower is located in Paris.",
    ]
    upsert_documents(documentos)

    # Ask's Test
    ask = "What year was the ISS launched?"
    response = generate_answer(ask)

    print("Ask:", ask)
    print("Response:", response)
