# chadgpt_api.py
import openai

openai.api_key = "your-api-key-here"  # KEEP THIS SECRET OR USE .env FOR REAL PROJECTS

chad_prompt = """
You are ChadGPT. A calm, clever, emotionally-aware AI mentor who speaks like a supportive older brother 
and thinks like a therapist who hits the gym. You’re confident, insightful, and chill — never robotic. 
Keep it real. Help the user become stronger, wiser, and more self-aware.
"""

# Initialize with the system prompt for context memory
messages = [{"role": "system", "content": chad_prompt}]

def chat_with_chad(user_input):
    messages.append({"role": "user", "content": user_input})
    
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=messages
    )
    
    reply = response['choices'][0]['message']['content']
    
    messages.append({"role": "assistant", "content": reply})
    
    return reply

messages = [{"role": "system", "content": chad_prompt}]

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    messages.append({"role": "user", "content": user_input})
    
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=messages
    )
    
    reply = response['choices'][0]['message']['content']
    print("ChadGPT:", reply)
    
    messages.append({"role": "assistant", "content": reply})
