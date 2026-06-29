from chatbot.chatbot import chatbot_response

while True:
    q = input("You: ")
    print("Bot:", chatbot_response(q))