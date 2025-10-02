
from config.openai import connect_openai
from config.pinecone import connect_pinecone
from services.embed_service import embed_text


def upsert_documents(docs: list):
    """Index documents on Pinecone"""
    vectors = []
    for i, doc in enumerate(docs):
        vectors.append({
            "id": f"doc-{i}",
            "values": embed_text(doc),
            "metadata": {"text": doc}
        })
    connect_pinecone().upsert(vectors=vectors)


def retrieve(query: str, top_k=3):
    """Find similar documents"""
    query_emb = embed_text(query)
    results = connect_pinecone().query(vector=query_emb, top_k=top_k, include_metadata=True)
    return [m["metadata"]["text"] for m in results["matches"]]


def generate_answer(query: str):
    """Make RAG with GPTT"""
    docs = retrieve(query)
    context = "\n".join(docs)
    prompt = f"""
    You're a helpful assistant. Please answer the user's question based on the documents below:

    Documents:
    {context}

    Ask: {query}

    Response:
    """
    resp = connect_openai().chat.completions.create(
        model="gpt-4o-mini", 
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )
    return resp.choices[0].message.content

