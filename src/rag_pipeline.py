from document_loader import load_knowledge_base
from text_splitter import split_knowledge_base
from vector_store import create_vector_store, search_vector_store
from gemini_client import generate_response
from conversation_memory import ConversationMemory
from sentence_transformers import SentenceTransformer


# Step 1: Load knowledge base
knowledge = load_knowledge_base()

# Step 2: Split document into chunks
chunks = split_knowledge_base(knowledge)

# Step 3: Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Step 4: Generate embeddings
embeddings = model.encode(chunks)

# Step 5: Create FAISS vector store
index, stored_chunks = create_vector_store(
    embeddings,
    chunks
)

# Step 6: Initialize conversation memory
memory = ConversationMemory(max_turns=5)


# Step 7: Rewrite follow-up questions
def rewrite_question(question, history):

    if not history:
        return question

    prompt = f"""
Rewrite the latest customer question into a
standalone question using the conversation history.

If the question is already clear, keep it unchanged.

Do not answer the question.
Return only the rewritten question.

Conversation History:
{history}

Latest Question:
{question}
"""

    print("\nUnderstanding customer question...", flush=True)

    rewritten = generate_response(prompt)

    if not rewritten:
        return question

    return rewritten.strip()


# Step 8: Generate customer support answer
def answer_customer_question(question, memory):

    history = memory.get_history()

    standalone_question = rewrite_question(
        question,
        history
    )

    print("\nSearch Query:", standalone_question)

    # Generate question embedding
    query_embedding = model.encode(
        standalone_question
    )

    # Retrieve relevant information
    relevant_chunks = search_vector_store(
        index,
        query_embedding,
        stored_chunks,
        top_k=2
    )

    context = "\n\n".join(relevant_chunks)

    # Construct prompt
    prompt = f"""
You are a professional customer support assistant
for TechStore.

Answer using only the provided company information.

Use conversation history to understand questions,
not as a source of company policies.

If information is unavailable, politely suggest
contacting customer support.

Do not invent company policies or information.

Conversation History:
{history}

Company Information:
{context}

Customer Question:
{standalone_question}

Provide a clear, accurate and friendly answer.
Keep the response concise.
"""

    print("\nGenerating customer support answer...", flush=True)

    answer = generate_response(prompt)

    if not answer:
        raise ValueError("Gemini returned an empty response")

    # Update conversation memory
    memory.add_message("Customer", question)
    memory.add_message("Assistant", answer)

    return answer


# Step 9: Run the application
if __name__ == "__main__":

    print("\nAI Customer Support Agent is ready!")
    print("Type 'exit' to close the application.")
    print("Type 'clear' to reset conversation memory.")

    while True:

        question = input("\nCustomer: ").strip()

        if question.lower() == "exit":

            print("Thank you for using TechStore Support!")
            break

        if question.lower() == "clear":

            memory.clear_history()
            print("Conversation history cleared!")
            continue

        if not question:
            continue

        try:

            answer = answer_customer_question(
                question,
                memory
            )

            print("\nAI Assistant:", answer)

        except Exception as error:

            print("\nError:", error)
            print("Please try again.")