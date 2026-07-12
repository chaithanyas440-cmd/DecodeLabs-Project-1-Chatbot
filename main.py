
print("---------------------------------------------------")
print("      Welcome to SmartBot - Your Rule Based Chatbot ")
print("---------------------------------------------------")


user_name = input("Before we start, what is your name? ")
user_name = user_name.strip()
print("Nice to meet you, " + user_name + "! You can start chatting with me.")
print("(Type 'bye', 'exit' or 'quit' anytime to end the chat)\n")

chat_running = True

while chat_running:
    user_input = input(user_name + ": ")
    user_input = user_input.lower()
    user_input = user_input.strip()

    if user_input == "hello" or user_input == "hi" or user_input == "hey":
        print("Bot: Hello there! How can I help you today?")

    elif user_input == "how are you":
        print("Bot: I am just a program, but I am doing great! Thanks for asking.")

    elif user_input == "what is your name":
        print("Bot: I am SmartBot, your rule-based chatbot.")

    elif user_input == "who made you":
        print("Bot: I was created by " + user_name + " as part of the DeCodeLabs internship task.")

    elif user_input == "what can you do":
        print("Bot: I can chat with you about simple topics like Python, AI, and answer basic questions.")

    elif user_input == "what is python":
        print("Bot: Python is a beginner-friendly, high-level programming language used for web development, AI, data science, and more.")

    elif user_input == "what is ai":
        print("Bot: AI stands for Artificial Intelligence. It means making machines smart enough to think and act like humans.")

    elif user_input == "thank you" or user_input == "thanks":
        print("Bot: You're welcome! Happy to help.")

    elif user_input == "bye" or user_input == "exit" or user_input == "quit":
        print("Bot: Goodbye, " + user_name + "! It was nice chatting with you.")
        chat_running = False

    else:
        print("Bot: Sorry, I did not understand that. Could you try asking something else?")

print("---------------------------------------------------")
print("                Chat session ended.                 ")
print("---------------------------------------------------")