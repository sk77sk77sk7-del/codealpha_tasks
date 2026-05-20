def get_response(user_input):
    """
    Function to evaluate the user's input and return a predefined reply.
    """
    # Clean and lowercase the input for easier matching
    user_input = user_input.lower().strip()
    
    # Key concept: if-elif rules for determining the response
    if user_input in ["hello", "hi", "hey"]:
        return "Hi!"
    elif user_input in ["how are you", "how are you?"]:
        return "I'm fine, thanks!"
    elif user_input in ["what is your name?", "who are you?"]:
        return "I am a simple rule-based chatbot."
    elif user_input in ["help"]:
        return "I can respond to simple greetings. Try saying 'hello' or 'how are you'."
    elif user_input in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye!"
    else:
        return "I'm sorry, I don't understand that. Could you try rephrasing?"

def start_chatbot():
    """
    Main function containing the loop for continuous chat.
    """
    print("--- Basic Chatbot ---")
    print("Type 'bye' or 'exit' to end the conversation.\n")
    
    # Key concept: loops to keep the conversation going
    while True:
        # Key concept: input/output
        user_input = input("You: ")
        
        # Call the response function
        response = get_response(user_input)
        
        # Output the bot's response
        print(f"Bot: {response}")
        
        # Break the loop if the user says bye
        if response == "Goodbye!":
            break

if __name__ == "__main__":
    start_chatbot()
