import argparse
import os
import sys
from typing import List

from dotenv import load_dotenv
from google import genai
from google.genai import types

import config
import prompts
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

    prompt_tokens = 0
    response_tokens = 0

    for _ in range(20):
        response = client.models.generate_content(
            model=config.AI_MODEL,
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=prompts.system_prompt
            ),
        )

        usage = response.usage_metadata
        if usage is None:
            raise RuntimeError("API request failed")
        if usage.prompt_token_count is None or usage.candidates_token_count is None:
            raise RuntimeError("API request failed")
        prompt_tokens += usage.prompt_token_count
        response_tokens += usage.candidates_token_count

        if response.candidates:
            for cand in response.candidates:
                if cand.content is not None:
                    messages.append(cand.content)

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
        if function_results:
            messages.append(types.Content(role="user", parts=function_results))
            continue

        if args.verbose:
            print(f"User prompt: {prompt}")
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Response tokens: {response_tokens}")
            print("Response:")
        print(response.text)
        return

    print(
        "It seems the model exceeded the iteration limit and has not produced a final response :("
    )
    sys.exit(1)


if __name__ == "__main__":
    main()
