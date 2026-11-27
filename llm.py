
import ollama
from retrieval import retrieve_documents


def generate_answer(question):

    # Retrieve relevant documents
    results = retrieve_documents(question)

    # Extract retrieved text
    documents = results["documents"][0]

    # Combine documents into context
    context = "\n\n".join(documents)

    # Generate answer using Llama 3.2
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "system",
                "content": """
You are an Employee Handbook assistant.

Rules:
1. Answer only using the provided context.
2. Do not make assumptions.
3. Do not combine unrelated policies.
4. If information is incomplete, clearly mention it.
5. Give short and accurate answers.
6. If the answer is unavailable, say so.
"""
            },
            {
                "role": "user",
                "content": f"""
Context:
{context}

Question:
{question}
"""
            }
        ]
    )

    return response["message"]["content"]


# Interactive RAG Chatbot
if __name__ == "__main__":

    print("\n===================================")
    print("   Employee Handbook RAG Chatbot")
    print("===================================")
    print("Ask questions about the Employee Handbook.")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() == "exit":
            print("\nChatbot: Goodbye!")
            break

        if not question:
            continue

        try:
            answer = generate_answer(question)

            print("\nChatbot:", answer)
            print()

        except Exception as e:
            print("\nError:", e)
            print()
