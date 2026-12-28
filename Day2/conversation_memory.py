from openai import OpenAI
from dotenv import load_dotenv
import os
import httpx

load_dotenv()

http_client = httpx.Client(
    trust_env=False
)


client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
    http_client=http_client
)

messages = []

print("=" * 40)
print("AI Assistant - Ollama")
print("=" * 40)


while True:
    user_input = input("\nYou: ")
    
    if user_input.lower() == "quit":
        print("GoodBye")
        break

    messages.append({
        "role":"user",
        "content":user_input
    })

    ai_reply = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    ).choices[0].message.content

    print("\nAI: ", ai_reply)

    messages.append({
        "role":"assistant",
        "content":ai_reply        
    })

    print("=============Conversion Memory===================")
    for message in messages:
        print(f"{message['role']} : {message['content']}")
    print("=============Conversion Memory===================")


