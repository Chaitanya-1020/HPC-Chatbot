from rag.chatbot import ask

while True:

    q = input("\nAsk : ")

    if q == "exit":

        break

    print()

    print(ask(q))