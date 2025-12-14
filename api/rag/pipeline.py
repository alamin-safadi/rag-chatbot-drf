from .embeddings import embed_text
from .vectorstore import search
from .llm import generate_answer

def rag_answer(question):
    q_emb = embed_text([question])[0]
    results = search(q_emb)

    context = "\n\n".join(results["documents"][0])

    prompt = f"""
Answer the question using ONLY the context below.
If not found, say "I don't know".

Context:
{context}

Question:
{question}
"""

    answer = generate_answer(prompt)
    return answer, results["metadatas"][0]
