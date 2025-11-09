from bot import SimpleBot

def main():
    print("Simple EchoBot Demo")
    print("Type 'exit' or 'quit' to stop the bot.\n")

    bot = SimpleBot()

    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ['exit', 'quit']:
                print("Bot: Goodbye!")
                break
            if not user_input:
                print("Bot: I didn't catch that. Please type something.")
                continue
            response = bot.get_response(user_input)
            print(f"Bot: {response}")
        except KeyboardInterrupt:
            print("\nInterrupted by user. Exiting...")
            break

if __name__ == "__main__":
    main()
