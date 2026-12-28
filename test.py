
import urllib.request
import urllib.error
import json

url = "http://127.0.0.1:11434/v1/chat/completions"

data = {
    "model": "qwen2.5:3b",
    "messages": [
        {"role": "user", "content": "Hello"}
    ],
    "stream": False
}

request = urllib.request.Request(
    url,
    data=json.dumps(data).encode("utf-8"),
    headers={"Content-Type": "application/json"}
)

try:
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({})
    )

    response = opener.open(request)

    print("Status:", response.status)
    print("Response:", response.read().decode())

except urllib.error.HTTPError as e:
    print("HTTP Status:", e.code)
    print("Error Details:", e.read().decode())

except Exception as e:
    print(type(e).__name__, str(e))
