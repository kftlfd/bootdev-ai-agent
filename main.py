import os
from dotenv import load_dotenv
from shmoogle import genai

load_dotenv()


def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Gemini API key required")

    client = genai.Client(api_key=api_key)

    prompt = (
        "Why is Boot.dev such a great place to learn backend "
        + "development? Use one paragraph maximum."
    )

    ans = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    usage = ans.usage_metadata
    if usage is None:
        raise RuntimeError("API request failed")

    print(f"User prompt: {prompt}")
    print(f"Prompt tokens: {usage.prompt_token_count}")
    print(f"Response tokens: {usage.candidates_token_count}")
    print("Response:")
    print(ans.text())


if __name__ == "__main__":
    main()
