import random

# ChadGPT.py
from ChadGPT_api import chat_with_chad

def chadgpt_response(user_input):
    responses = [
        "Interesting... tell me more.",
        "Why do you feel that way?",
        "I hear you. Keep going.",
        "Tell me about that. Don’t hold back.",
        "I’m with you. What’s next?",
        "That’s a good thought. Let’s expand on that.",
    ]
    
    if "sad" in user_input.lower():
        return "Even strong people get tired. You’re doing better than you think."
    elif "happy" in user_input.lower():
        return "Let’s build on that. Success loves momentum."
    elif "goals" in user_input.lower():
        return "Let’s break that down. What’s the first step you’re thinking?"
    elif "tired" in user_input.lower():
        return "Even the strongest rest. What’s wearing you out?"
    elif "love" in user_input.lower():
        return "Real love starts with respecting yourself first. Speak on it."
    elif "exit" in user_input.lower():
        return "Goodbye. Stay sharp, champion."
    else:
        return random.choice(responses)

print("Welcome to ChadGPT — your no-nonsense motivational AI. Type 'exit' to leave.")

while True:
    user_input = input("You: ")
    response = chadgpt_response(user_input)
    print("ChadGPT:", response)
    if user_input.lower() == "exit":
        break

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("ChadGPT: Goodbye.")
        break
    else:
        print("ChadGPT: Tell me more.")

