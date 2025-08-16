# Simple AI Chatbot
import random
import re

def chatbot_response(user_input):
    user_input = user_input.lower()

    # Predefined patterns and responses
    responses = {
        r"(hi|hello|hey)": [
            "Hello! 👋",
            "Hey there!",
            "Hi! How can I help you?"
        ],
        r"(how are you|how's it going)": [
            "I'm just a bot, but I'm doing great! 😃",
            "Feeling chatty today!",
            "All systems running smoothly 🚀"
        ],
        r"(your name|who are you)": [
            "I'm your friendly chatbot 🤖",
            "Call me PyBot!",
            "Just a simple AI assistant."
        ],
        r"(bye|goodbye|exit)": [
            "Goodbye! 👋",
            "See you later!",
            "Bye! Have a great day!"
        ]
    }

    # Match user input against patterns
    for pattern, resp_list in responses.items():
        if re.search(pattern, user_input):
            return random.choice(resp_list)

    # Default fallback
    return random.choice([
        "Interesting... tell me more 🤔",
        "I see, please continue...",
        "Hmm, I'm not sure I understand, but I'm listening 👂"
    ])

def main():
    print("🤖 PyBot: Hello! Type 'bye' to quit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["bye", "exit", "quit"]:
            print("🤖 PyBot: Goodbye!")
            break
        response = chatbot_response(user_input)
        print("🤖 PyBot:", response)

if __name__ == "__main__":
    main()
