# DecodeLabs - Artificial Intelligence
# Project 1: Rule-Based AI Chatbot

print("=" * 55)
print("          RULE-BASED AI CHATBOT")
print("=" * 55)
print("Bot: Hello! I am your Rule-Based AI Chatbot.")
print("Bot: You can ask me simple questions.")
print("Bot: Type 'bye', 'exit', or 'quit' to end the chat.")
print()

while True:
    user_input = input("You: ").strip().lower()

    if user_input in ["hello", "hi", "hey", "hii"]:
        print("Bot: Hello! Nice to meet you. How can I help you?")
    elif "how are you" in user_input:
        print("Bot: I'm doing great! Thanks for asking.")
    elif "your name" in user_input or "who are you" in user_input:
        print("Bot: I am a Rule-Based AI Chatbot created using Python.")
    elif "what can you do" in user_input:
        print("Bot: I can respond to predefined messages using if-else rules.")
    elif "artificial intelligence" in user_input or user_input == "ai":
        print("Bot: Artificial Intelligence enables computers to perform tasks that normally require human intelligence.")
    elif "python" in user_input:
        print("Bot: Python is a popular programming language used for AI, data science, automation, and software development.")
    elif "thank" in user_input:
        print("Bot: You're welcome!")
    elif user_input in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a great day!")
        break
    else:
        print("Bot: Sorry, I don't understand that yet. Try asking something simple.")
