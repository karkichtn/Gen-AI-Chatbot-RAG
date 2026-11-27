
from embedding_generator import model
from vector_store import collection


def retrieve_documents(query, k=5):

    # Convert question into embedding
    query_embedding = model.encode([query])

    # Search in ChromaDB
    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=k,
        include=["documents", "distances", "metadatas"]
    )

    return results


# Test retrieval
if __name__ == "__main__":

    question = "What health benefits do employees receive?"

    results = retrieve_documents(question)

    for i, doc in enumerate(results["documents"][0]):
        print(f"\nResult {i+1}:")
        print("Chunk ID:", results["ids"][0][i])
        print(doc)
        print("Distance:", results["distances"][0][i])
