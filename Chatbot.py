def chatbot():

    print("Welcome to CodeAlpha Chatbot!")
    print("Type 'bye' to exit.")

    while True:
        message = input("You: ").lower()

        if message == "hello" or message == "hi" or message == "hey":
            print("Bot: Hi! How are you?")

        elif message == "how are you":
            print("Bot: I'm fine, thanks!")

        elif message == "what is your name":
            print("Bot: I'm CodeAlpha Bot!")

        elif message == "help":
            print("Bot: I can respond to greetings, tell you my name, and say goodbye.")

        elif message == "bye":
            print("Bot: Goodbye! Have a nice day!")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()
