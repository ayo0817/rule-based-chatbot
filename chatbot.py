responses = {
    "hello": "Hi there! How can I help you today?",
    "hi": "Hello! Nice to meet you.",
    "how are you": "I'm running perfectly, thanks for asking!",
    "what is your name": "I'm Ayobot, a rule-based chatbot.",
    "what can you do": "I can answer a few questions. Try 'help'.",
    "help": "Try: hello, how are you, what is your name, thanks.",
    "thanks": "You're welcome!",
    "good morning": "Good morning! Hope your day goes well.",
    "who made you": "I was built by Ayomide as part of the DecodeLabs AI training.",
    "tell me a joke": "Why do programmers prefer dark mode? Because light attracts bugs.",
}

EXIT_COMMANDS = {"bye", "exit", "quit"}

print("Ayobot: Hello! Type 'bye' to exit.")

while True:
    raw_text = input("You: ")
    clean_text = raw_text.lower().strip().strip("!?.,")

    if not clean_text:
        continue

    if clean_text in EXIT_COMMANDS:
        print("Ayobot: Goodbye!")
        break

    reply = responses.get(clean_text, "Sorry, I don't understand that. Type 'help'.")
    print("Ayobot:", reply)