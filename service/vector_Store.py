import chromadb
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

client = chromadb.Client()

collection = client.get_or_create_collection(name="my_collection")

def add_to_vector_store(chunks):
    documents = []
    embeddings = []
    ids = []
    for i, chunk in enumerate(chunks):
        text = chunk.page_content  # the actual text of the chunk

        # Convert text to a list of numbers
        # e.g. "revenue was 5M" → [0.12, -0.34, 0.87, ...]
        vector = embedding_model.encode(text).tolist()

        documents.append(text)
        embeddings.append(vector)
        ids.append(f"chunk_{i}")  # unique ID like "chunk_0", "chunk_1"

    # Store everything in ChromaDB
    collection.add(
        documents=documents,
        embeddings=embeddings,
        ids=ids
    )
    return True


def search_chunks(query: str, top_k: int = 3):
    """
    Takes the user's question
    Converts it to an embedding
    Finds the top_k most similar chunks in ChromaDB
    Returns those chunks as a single string (the context)
    """

    # Convert the question to numbers (same embedding model)
    query_vector = embedding_model.encode(query).tolist()

    # Search ChromaDB for the closest matching chunks
    results = collection.query(
        query_embeddings=[query_vector],
        n_results=top_k   # return top 3 most relevant chunks
    )

    # results["documents"][0] is a list of matching texts
    # Join them into one big context string
    if results["documents"] and results["documents"][0]:
        context = "\n\n".join(results["documents"][0])
    else:
        context = "No relevant information found in the document."

    return context