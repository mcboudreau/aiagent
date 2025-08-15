import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.call_function import call_function, available_functions
from config import MAX_ITERATIONS


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
system_prompt = """
You are a helpful AI coding agent with access to file system tools.

When a user asks a question about code or files, you MUST use the available functions to explore the file system and examine the code before answering.

Available functions:
- get_files_info: List files and directories  
- get_file_content: Read file contents
- run_python_file: Execute Python files
- write_file_content: Write or modify files

Always start by using get_files_info to see what files are available, then examine relevant files with get_file_content.

All paths should be relative to the working directory.
"""


def main():
    verbose = "--verbose" in sys.argv
        
    if len(sys.argv) < 2:
        print("No command line argument provided.")
        sys.exit(1)
    user_prompt = " ".join(sys.argv[1:])

    if verbose:
        print(f"User prompt: {user_prompt}\n")
    
    messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    for i in range(0,MAX_ITERATIONS-1):
        try:
            final_response = generate_content(client, messages, verbose)
            if final_response:
                print("Final Response:\n")
                print(final_response)
                break
        except Exception as e:
            print(f'Error in generate_content: {e}')

def generate_content(client, messages, verbose):
    response = client.models.generate_content(
    model = "gemini-2.0-flash-001",
    contents = messages,
    config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
    )
    
    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if response.candidates and response.function_calls:
        for candidate in response.candidates:
            messages.append(candidate.content)
    
    if not response.function_calls:
        return response.text

    response_list = []

    for function_call_part in response.function_calls:
        func_result = call_function(function_call_part, verbose)
        if (not func_result.parts[0].function_response.response or not func_result.parts):
            raise Exception(f"No resulting function")
        if verbose:
            print(f"-> {func_result.parts[0].function_response.response}")
        response_list.append(func_result.parts[0])

    messages.append(types.Content(role="user", parts=response_list))

    return None

if __name__ == "__main__":
    main()
