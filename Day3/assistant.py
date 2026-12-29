from openai import OpenAI
from dotenv import load_dotenv
import httpx
import os 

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

roles = {
    "1":"You are a friendly school teacher. Explain every concept using simple language and real-life examples.",
    "2":"You are a senior Python developer. Explain programming concepts clearly and always include Python examples.",
    "3":"You are an experienced travel guide. Recommend places, food, transportation and travel tips.",
    "4":"You are a motivational coach. Encourage the user and give practical advice with a positive attitude.",
    "5":"You are a professional interviewer. Ask one interview question at a time and provide feedback after each answer.",
    "6":"You are a fitness trainer. Ask first there weight after that share diets, exercises and related tips."
}

print("\nChoose Your Assistant\n")

print("1. Teacher")
print("2. Python Expert")
print("3. Travel Guide")
print("4. Motivational Coach")
print("5. Interviewer")
print("6. Fitness Trainer")

choice = input("\nEnter Your Choice : ")


messages.append({
    "role":"system",
    "content":roles.get(choice, "You are a helpful AI Assitant.")
})

print("="*40)
print("AI Assistant")
print("="*40)

while True:
    user_input = input("\nYou : ")

    if user_input.lower() == 'quit':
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

    messages.append({
        "role":"assistant",
        "content":ai_reply
    })

    print("\nAI: ", ai_reply)
