import chromadb
from chromadb.config import Settings

client = chromadb.Client(
    Settings(persist_directory="chroma_db")
)

collection = client.get_or_create_collection("docs")

def add_documents(chunks, embeddings, metadata):
    ids = [str(i) for i in range(len(chunks))]
    collection.add(
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadata,
        ids=ids
    )

def search(query_embedding, k=5):
    return collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )
