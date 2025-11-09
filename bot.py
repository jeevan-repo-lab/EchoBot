class SimpleBot:
    """A simple chatbot that reverses user messages."""

    def __init__(self):
        print("[SimpleBot] Bot initialized. Ready to receive messages.")

    def get_response(self, message: str) -> str:
        reversed_message = message[::-1]
        response = f"Reversed: {reversed_message}"
        return response
