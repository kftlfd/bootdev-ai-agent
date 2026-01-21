import os
from dotenv import load_dotenv
from shmoogle import genai

load_dotenv()


def main():
    print("Hello from agent!")

    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Gemini API key required")

    client = genai.Client(api_key=api_key)

    ans = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
    )

    print(ans.text())


if __name__ == "__main__":
    main()
