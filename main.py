import os, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt



def main():
    print("Hello from ai-agent!")

    parser = argparse.ArgumentParser(description="AI_agent")
    parser.add_argument("user_request", type=str, help="Write a request")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_request)])]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    print(f"Key found: {api_key is not None}")
    if api_key == None:
        raise RuntimeError("check that you have the right api-key")


    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages, 
        config=types.GenerateContentConfig(system_instruction=system_prompt),
    )

    if not response.usage_metadata:
        raise RuntimeError("request failed, most likely out of tokens")
    if args.verbose:
        print(f"User prompt: {args.user_request}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    print(f" Response: {response.text}")
    
if __name__ == "__main__":
    main()
