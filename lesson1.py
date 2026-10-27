def ask_assistant(message):
    response = "You asked: " + message
    print(response)

user_message = input("Ask Inansco: ")

answer = ask_assistant(user_message)

print("Inansco:", answer)