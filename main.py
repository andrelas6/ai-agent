import argparse
import json
import os

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

from llm.available_functions import available_functions
from llm.call_function import call_function
from test_data.prompts import system_prompt_functions

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key == None:
    raise Exception("OPENROUTER_API_KEY not set")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)


def call_model() -> None:
    messages: list = [
        {"role": "system", "content": system_prompt_functions},
        {
            "role": "user",
            "content": args.user_prompt,
        },
    ]

    def inner(messages: list) -> bool:
        response = client.chat.completions.create(
            model="google/gemma-4-31b-it", messages=messages, tools=available_functions
        )
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(
                f"Prompt tokens: {response.usage.prompt_tokens if response.usage != None else 0}"
            )
            print(
                f"Response tokens: {response.usage.completion_tokens if response.usage != None else 0}"
            )

        model_response = response.choices[0].message
        result = {}
        if model_response.tool_calls:
            for tool_call in model_response.tool_calls:
                if tool_call.type == "function":
                    result = call_function(tool_call, verbose=args.verbose)
                    if args.verbose:
                        print(f"-> {result['content']}")
        else:
            print(f"Final response:\n{model_response.content}")
            return True

        messages.append(model_response)
        messages.append(result)
        return False

    for _ in range(15):
       result = inner(messages)
       if result:
           break;


call_model()
