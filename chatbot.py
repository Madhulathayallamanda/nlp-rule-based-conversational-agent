import re

def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text

def get_response(user_input):
    user_input = preprocess(user_input)

    if any(word in user_input for word in ["hello", "hi", "hey"]):
        return "Hello! How can I help you?"

    if "nlp" in user_input:
        return "Natural Language Processing helps computers understand text."

    if "research" in user_input:
        return "Research involves experimentation and evaluation."

    if any(word in user_input for word in ["bye", "exit", "quit"]):
        return "Goodbye!"

    return "Sorry, I didn't understand that."

def chat():
    print("Chatbot started. Type 'exit' to stop.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Bot: Goodbye!")
            break
        print("Bot:", get_response(user_input))

if __name__ == "__main__":
    chat()
