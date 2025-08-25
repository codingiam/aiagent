import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from config import model_name, system_prompt
from call_function import available_functions, call_function

verbose = False

def main():
    global verbose

    load_dotenv()

    args = sys.argv[1:]

    if len(args) != 0:
        verbose = args[-1] == "--verbose"
        if verbose:
            args = args[0:-1]

    if len(args) == 0:
        print("AI Code Assistant")
        print("No prompt provided")
        sys.exit(1)

    prompt = " ".join(args)

    if verbose:
        print(f"User prompt: {prompt}")

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]

    generate_content(client, messages)


def generate_content(client, messages):
    response = client.models.generate_content(
        model=model_name,
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
    )

    if verbose:
        usage_metadata = response.usage_metadata
        print("Prompt tokens:", usage_metadata.prompt_token_count)
        print("Response tokens:", usage_metadata.candidates_token_count)

    if response.function_calls:
        function_responses = []
        for function_call_part in response.function_calls:
            function_call_result = call_function(function_call_part, verbose)
            if not function_call_result.parts or not function_call_result.parts[0].function_response:
                raise Exception("Function call failed")
            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            function_responses.append(function_call_result.parts[0])
        return function_responses
    else:
        print(response.text)
        return response.text


if __name__ == "__main__":
    main()
