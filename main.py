import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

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
        model='gemini-2.0-flash-001', contents=messages
    )

    if verbose:
        usage_metadata = response.usage_metadata
        print("Prompt tokens:", usage_metadata.prompt_token_count)
        print("Response tokens:", usage_metadata.candidates_token_count)

    print("Response:")
    print(response.text)


if __name__ == "__main__":
    main()
