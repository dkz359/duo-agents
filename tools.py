import json
import os
from urllib.request import Request, urlopen
from dotenv import load_dotenv

# https://docs.langsearch.com/
def search(query: str) -> str:
    load_dotenv()

    request = Request(
        "https://api.langsearch.com/v1/web-search",
        data=json.dumps({
            "query": query,
            "count": 5, "contents": {"text": True}, "freshness": "noLimit"
        }).encode(),
        headers={
            "Authorization": os.getenv("LANGSEARCH_API_KEY"),
            "Content-Type": "application/json"
        }
    )
    with urlopen(request, timeout=30) as response:
        result = json.load(response)
    print("Input tokens:", result["usage"]["input_tokens"])
    print("Output tokens:", result["usage"]["output_tokens"])
    for source in result["data"]["webPages"]["value"]:
        print(source["name"], source["url"])


if __name__ == "__main__":
    print("hi")