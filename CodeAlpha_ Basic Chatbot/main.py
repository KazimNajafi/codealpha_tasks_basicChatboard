def get_response(message):
    msg = message.lower().strip()
    if msg in ["hello", "hi", "hey"]:
        return "Hey there! How's it going?"
    elif msg in ["how are you", "how are you?"]:
        return "I'm doing great, thanks for asking! What about you?"
    elif msg in ["i'm fine", "fine", "good", "i'm good", "not bad"]:
        return "That's awesome to hear! Is there anything I can help you with?"
    elif msg in ["what is your name", "what's your name", "who are you"]:
        return "I'm kazim, a simple chatbot built with Python!"
    elif msg in ["what can you do", "help"]:
        return "I can chat with you! Try saying hello, asking how I am, or tell me a joke."
    elif msg in ["tell me a joke", "joke"]:
        return "Why do programmers hate nature? Because it has too many bugs! :)"
    elif msg in ["thank you", "thanks"]:
        return "No problem at all! Happy to help."
    elif msg in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! Hope to chat with you again soon!"
    else:
        return "Hmm, I'm not sure how to respond to that. Try saying 'hello' or 'help'!"
def chat():
    print("=" * 40)
    print("   CodeBot — Simple Python Chatbot")
    print("   Type 'bye' to exit the chat.")
    print("=" * 40 + "\n")
    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        response = get_response(user_input)
        print(f"Bot: {response}\n")
        if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
            break
chat()