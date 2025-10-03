# Simple Rule-Based Chatbot in Python

def chatbot():
    """
    This function simulates a simple rule-based chatbot.
    """
    print("🤖 Hello! I'm a simple chatbot. Type 'bye' to exit.")
    print("You can ask me things like 'how are you?', 'what's your name?', or 'tell me a joke'.")

    # This loop will continue forever until the user types 'bye'
    while True:
        # Get input from the user
        user_input = input("You: ").lower() # Convert input to lowercase for easier matching

        # --- Rule-based responses using if-elif-else ---

        # Greeting responses
        if 'hello' in user_input or 'hi' in user_input:
            print("Chatbot: Hello there!")

        # Inquiry about well-being
        elif 'how are you' in user_input:
            print("Chatbot: I'm just a bunch of code, but I'm doing great! Thanks for asking.")

        # Name inquiry
        elif 'what is your name' in user_input or "what's your name" in user_input:
            print("Chatbot: You can call me Chatterbox.")

        # Ask for a joke
        elif 'joke' in user_input:
            print("Chatbot: Why don't scientists trust atoms? Because they make up everything!")

        # The 'bye' keyword will break the loop and end the chat
        elif 'bye' in user_input or 'quit' in user_input:
            print("Chatbot: Goodbye! Have a great day.")
            break # This exits the while loop

        # Default response if no other rule is met
        else:
            print("Chatbot: Sorry, I don't understand that. Can you ask me something else?")

# This line starts the chatbot function when the script is run
if __name__ == "__main__":
    chatbot()
