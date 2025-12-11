import sys

print("Chatbot: Hello! I am your rule-based chatbot. Type 'bye' to exit.\n")

def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input or "hey" in user_input:
        return "Hello! How can I help you today?"

    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking."

    elif "name" in user_input:
        return "I'm your simple rule-based chatbot."

    elif "bye" in user_input:
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I didn't understand that."

while True:
    sys.stdout.write("You: ")
    sys.stdout.flush()

    user_message = sys.stdin.readline().strip()

    if not user_message:
        continue

    if user_message.lower() == "bye":
        print("Chatbot:", chatbot_response(user_message))
        break

    response = chatbot_response(user_message)
    print("Chatbot:", response)
