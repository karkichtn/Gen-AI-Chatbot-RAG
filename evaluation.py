
from retrieval import retrieve_documents


def hit_rate_at_k(retrieved_ids, relevant_ids, k=5):
    """
    Returns 1 if at least one relevant chunk
    appears in the top K retrieved chunks.
    Otherwise returns 0.
    """
    top_k = retrieved_ids[:k]

    return int(any(doc_id in relevant_ids for doc_id in top_k))


# Test dataset
# Add manually verified relevant chunk IDs for each question.

test_cases = [
    {
        "question": "What health benefits do employees receive?",
        "relevant_ids": ["169", "79"]
    },
    {
        "question": "What are the sick leave policies?",
        "relevant_ids": None
    },
    {
        "question": "What is the workers compensation policy?",
        "relevant_ids": None
    },
    {
        "question": "What are the employee insurance benefits?",
        "relevant_ids": None
    }
]



if __name__ == "__main__":

    print("\n========== CHUNK INSPECTION ==========\n")

    for case in test_cases:

        question = case["question"]

        results = retrieve_documents(question, k=5)

        retrieved_ids = results["ids"][0]
        retrieved_docs = results["documents"][0]

        print("\nQuestion:", question)
        print("=" * 70)

        for i, doc in enumerate(retrieved_docs):

            chunk_id = retrieved_ids[i]

            print("\nChunk ID:", chunk_id)
            print("Content:")
            print(doc)
            print("-" * 70)
