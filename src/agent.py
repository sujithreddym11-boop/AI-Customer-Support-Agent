from google.genai import types

from gemini_client import client, MODELS
from tools import (
    track_order,
    check_refund_status,
    create_support_ticket
)
from rag_pipeline import answer_customer_question
from conversation_memory import ConversationMemory


# Initialize conversation memory
memory = ConversationMemory(max_turns=5)


# Tool 1: Search company policies
def search_company_policies(question: str) -> str:
    """Answer questions about company policies,
    delivery, returns, payments and warranty."""

    return answer_customer_question(
        question,
        ConversationMemory()
    )


# Tool 2: Track an order
def order_tracking(order_id: str) -> dict:
    """Retrieve delivery status for a specific order ID."""

    print("Executing order tracking tool...", flush=True)

    return track_order(order_id)


# Tool 3: Check refund status
def refund_tracking(order_id: str) -> dict:
    """Retrieve refund status for a specific order ID."""

    print("Executing refund tracking tool...", flush=True)

    return check_refund_status(order_id)


# Tool 4: Create a support ticket
def support_ticket(issue: str) -> dict:
    """Create a local support ticket after the
    customer explicitly confirms ticket creation."""

    print("Executing support ticket tool...", flush=True)

    return create_support_ticket(issue)


# Main AI agent function
def run_agent(question, memory):

    history = memory.get_history()

    prompt = f"""
You are TechStore's AI customer support agent.

Use the appropriate available tool to answer
the customer's question.

Rules:

1. Use the policy search tool for company policies.
2. Use order tracking for individual order status.
3. Use refund tracking for individual refund status.
4. Ask for an order ID if it is missing.
5. Never invent order information.
6. Ask for explicit confirmation before creating
   a support ticket.
7. Treat conversation history as context,
   not as verified company information.
8. Be concise, professional and friendly.

Conversation History:
{history}

Customer Question:
{question}
"""

    available_tools = [
        search_company_policies,
        order_tracking,
        refund_tracking
    ]

    # Ticket creation requires an explicit command
    if question.lower().startswith("confirm ticket:"):

        issue = question.split(":", 1)[1].strip()

        result = support_ticket(issue)

        if result["success"]:
            answer = (
                "Your local support ticket has been "
                f"created. Ticket ID: {result['ticket_id']}"
            )
        else:
            answer = result["message"]

    else:

        response = client.models.generate_content(
            model=MODELS[0],
            contents=prompt,
            config=types.GenerateContentConfig(
                tools=available_tools
            )
        )

        answer = response.text

        if not answer:
            raise ValueError("Empty agent response")

    memory.add_message("Customer", question)
    memory.add_message("Assistant", answer)

    return answer


# Run the agent
if __name__ == "__main__":

    print("\nTechStore AI Agent is ready!")
    print("Type 'exit' to close.")
    print("Type 'clear' to reset memory.")
    print("To create a ticket, type:")
    print("confirm ticket: your issue")

    while True:

        question = input("\nCustomer: ").strip()

        if question.lower() == "exit":
            print("Thank you for using TechStore!")
            break

        if question.lower() == "clear":
            memory.clear_history()
            print("Conversation cleared!")
            continue

        if not question:
            continue

        try:

            answer = run_agent(question, memory)

            print("\nAI Agent:", answer)

        except Exception as error:

            print("Agent Error:", error)
            print("Please try again.")