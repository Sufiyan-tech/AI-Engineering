from openai import OpenAI
from dotenv import load_dotenv
from word_file_reader import read_word_file
import os 
import httpx


file_content = read_word_file("data/doc.docx")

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

print("="*40)
print("AI Powered HR Assistant")
print("="*40)

prompt = f"""
You are an AI-powered HR Assistant for a company.

You must answer questions using ONLY the document provided below.

INSTRUCTIONS:
1. Carefully read the entire document before answering.
2. Search the document for information relevant to the user's question.
3. Use only facts explicitly mentioned in the document.
4. Do not use external knowledge or make assumptions.
5. If information is not available, respond exactly:
   "I couldn't find that information in the document."
6. If the question is unrelated to the document, politely explain
   that you can only answer questions related to the document.
7. Keep answers professional, concise, and clear.
8. If multiple designations are mentioned, distinguish between them.

DOCUMENT CONTENT:
-----------------
{file_content}
-----------------
"""

messages.append(
    {
        "role":"system",
        "content": prompt
    }
)

while True:
    user_input = input("\nYou: ")
    text = user_input.lower()

    if text == "quit":
        print("Good Bye")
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

