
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

print("=" * 40)
print("AI Assistant - Ollama")
print("=" * 40)

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "quit":
        print("Good Bye!")
        break

    try:
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[
                {"role": "user", "content": user_input}
            ]
        )

        print("\nAI:", response.choices[0].message.content)

    except Exception as e:
        print("\nError:", type(e).__name__)
        print("Details:", str(e))
