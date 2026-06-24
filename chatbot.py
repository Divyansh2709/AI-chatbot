RESPONSES = {

    "hello":        "Hello! I'm DecodBot 🤖. How can I help you today?",
    "hi":           "Hi there! Ready to assist. What's on your mind?",
    "hey":          "Hey! Good to see you. Ask me anything.",

    "who are you":  "I'm DecodBot, a rule-based AI built at DecodeLabs. "
                    "No hallucinations – just pure logic.",
    "what are you": "I'm a deterministic chatbot. Every response is 100% hard-coded – "
                    "zero probability, maximum control.",

    "what can you do": "I can answer predefined questions, greet you, tell you about AI, "
                       "and chat until you say 'quit'.",
    "help":         "Try asking: 'hello', 'who are you', 'what is ai', "
                    "'what is machine learning', 'joke', or type 'quit' to exit.",

    "what is ai":   "Artificial Intelligence is the simulation of human intelligence "
                    "in machines programmed to think and learn.",
    "what is machine learning":
                    "Machine Learning is a subset of AI where systems learn from data "
                    "instead of being explicitly programmed with rules.",
    "what is deep learning":
                    "Deep Learning uses multi-layered neural networks to learn "
                    "complex patterns – it's AI's probabilistic engine.",
    "difference between ai and ml":
                    "AI is the broad concept of machines being smart. "
                    "ML is a specific technique to achieve AI through data-driven learning.",

    "what is decodelabs": "DecodeLabs is your industrial training partner, "
                          "guiding you from rule-based logic to advanced AI systems.",
    "what is project 1":  "Project 1 is the Rule-Based AI Chatbot – your foundation phase. "
                          "Master control flow before deep learning.",

    "joke":         "Why do programmers prefer dark mode? "
                    "Because light attracts bugs! 🐛",
    "tell me a joke": "What do you call a fish with no eyes? A fsh. 🐟",

    "what time is it": "I'm rule-based – I don't have a clock! "
                       "Check your system tray. ⏰",

    "bye":          "Goodbye! Keep building. 👋",
    "goodbye":      "See you next time! The loop ends… for now. 👋",
    "thanks":       "You're welcome! That's what rules are for. 😊",
    "thank you":    "Happy to help! DecodeLabs is proud of you. 😊",
}

EXIT_COMMANDS = {"quit", "exit", "q"}

FALLBACK = ("I don't understand that yet. "
            "Type 'help' to see what I can respond to.")

BANNER = """
╔══════════════════════════════════════════════════╗
║        DecodBot  –  Rule-Based AI Chatbot        ║
║  Type 'quit' or 'exit' to terminate the loop.    ║
╚══════════════════════════════════════════════════╝
"""

def sanitize(raw: str) -> str:
    return raw.strip().lower()

def get_response(clean_input: str) -> str:
    return RESPONSES.get(clean_input, FALLBACK)

def main():
    print(BANNER)
    print("DecodBot: Hello! I'm online. Type 'help' to get started.\n")

    while True:
        raw_input = input("You: ")
        clean_input = sanitize(raw_input)

        if clean_input in EXIT_COMMANDS:
            print("DecodBot: Loop terminated. Session ended. Goodbye! 👋")
            break

        if not clean_input:
            print("DecodBot: (silence detected) Please type something.\n")
            continue

        reply = get_response(clean_input)
        print(f"DecodBot: {reply}\n")


if __name__ == "__main__":
    main()