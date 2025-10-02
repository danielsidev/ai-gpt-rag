import os
from pinecone import Pinecone, ServerlessSpec
PINECONE_API_KEY = os.getenv('PINECONE_API_KEY')
INDEX_NAME = "gpt-index"

def connect_pinecone():
    pc = Pinecone(api_key=PINECONE_API_KEY)
    index = pc.Index(INDEX_NAME)
    return index

def pinecone():
    pc = Pinecone(api_key=PINECONE_API_KEY)    
    return pc

def create_index():
    pc = pinecone() # Get the Pinecone client instance
    if INDEX_NAME not in [i["name"] for i in pc.list_indexes()]:
        pc.create_index(
            name=INDEX_NAME,
            dimension=1536,  # dimensão padrão do modelo de embeddings da OpenAI
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1")
        )
