# Greeting the user
print("Hello, I am an AI Bot. What's your name?")

# Get user input
name = input()

# Respond to the User's name
print(f"Nice to meet you {name}!")

# Ask a question
print("How are you feeling today? Good/Bad : ")
mood = input().lower()

# Use conditional statements

if mood == "good":
    print("It's great to hear that!")
elif mood == "bad":
    print("I'm sorry to hear that, I hope it gets better!")
else:
    print("I get it, sometimes its hard to put into words what you feel")

# End the conversation

print(f"It was nice chatting with you {name}. Goodbye!")