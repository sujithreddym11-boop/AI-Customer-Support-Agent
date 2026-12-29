class ConversationMemory:

    def __init__(self, max_turns=5):

        self.history = []
        self.max_turns = max_turns

    def add_message(self, role, content):

        self.history.append({
            "role": role,
            "content": content
        })

        self.history = self.history[
            -(self.max_turns * 2):
        ]

    def get_history(self):

        formatted_history = []

        for message in self.history:

            formatted_history.append(
                f"{message['role']}: {message['content']}"
            )

        return "\n".join(formatted_history)

    def clear_history(self):

        self.history = []


if __name__ == "__main__":

    memory = ConversationMemory()

    memory.add_message(
        "Customer",
        "Can I return a laptop?"
    )

    memory.add_message(
        "Assistant",
        "Yes, eligible products can be returned within 7 days."
    )

    print("Conversation history:")
    print(memory.get_history())