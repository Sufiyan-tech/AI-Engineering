from openai import OpenAI
from dotenv import load_dotenv
import httpx
import os
from tool_manager import execute_tool
from tools import read_text_file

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
    "content":roles.get(choice,  "You are a helpful AI Assitant.")
})



while True:
    user_input = input("\nYou: ")

    text = user_input.lower()

    if text == "quit":
        print("Good Bye")
        break

    if text.startswith("summarize "):
        filename = user_input[10:].strip()
        question = "What is the project budget?"
        file_content = read_text_file(
            "data/"+filename
        )
        prompt = f"""
        You are given a document. Answer the user's question using only the information present in the document.

        if the answer is not available, say:
        'I couldn't find that information in the document.'

        Document:{file_content}
        Question:{question}
        """

        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[
                {
                    "role":"system",
                    "content":"You are a helpful assistant."
                },
                {
                    "role":"user",
                    "content":prompt
                }
            ]
        )

        print("\nAI: ", response.choices[0].message.content)
        continue

    if text.startswith("explain"):
        filename = user_input[8:].strip()
        file_content = read_text_file(
            "data/"+filename
        )    

        prompt = f"""
        Explain the following document.

        Document:
        {file_content}
        """

        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[
                {
                    "role":"system",
                    "content":"You are a helpful assistant."
                },
                {
                    "role":"user",
                    "content":prompt
                }
            ]
        )

        print("\nAI: ", response.choices[0].message.content)
        continue


    tool_result = execute_tool(user_input)
    if tool_result:
        print("\nAI: ", tool_result)
        continue    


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


