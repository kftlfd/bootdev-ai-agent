import os
import argparse
from typing import List
from dotenv import load_dotenv
import prompts
from shmoogle import genai
from shmoogle.genai import types
from call_function import available_functions, call_function


def get_args():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Verbose output")
    args = parser.parse_args()

    class Args:
        prompt: str = args.user_prompt
        verbose: bool = args.verbose

    return Args()


def main():
    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Gemini API key required")

    args = get_args()

    client = genai.Client(api_key=api_key)

    prompt = args.prompt

    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=prompts.system_prompt
        ),
    )

    usage = response.usage_metadata
    if usage is None:
        raise RuntimeError("API request failed")

    function_results: List[types.Part] = []
    if response.function_calls:
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, args.verbose)

            if not function_call_result.parts:
                raise RuntimeError("No result from function call")

            func_response_part = function_call_result.parts[0]

            function_response = func_response_part.function_response
            if not function_response or not function_response.response:
                raise RuntimeError("No function response")

            function_results.append(func_response_part)

            if args.verbose:
                print(f"-> {function_response.response}")

    if args.verbose:
        print(f"User prompt: {prompt}")
        print(f"Prompt tokens: {usage.prompt_token_count}")
        print(f"Response tokens: {usage.candidates_token_count}")
        print("Response:")
    print(response.text())


if __name__ == "__main__":
    main()
