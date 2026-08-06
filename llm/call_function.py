import json

from openai.types.chat import ChatCompletionMessageFunctionToolCall

from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file


def call_function(
    tool_call: ChatCompletionMessageFunctionToolCall, verbose: bool = False
) -> dict:
    function_name = tool_call.function.name
    function_args = json.loads(tool_call.function.arguments or "{}")
    tool_call_id = tool_call.id
    if verbose:
        print(f" - Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")

    result = (
        function_map[function_name]("./calculator", **function_args)
        if function_map.get(function_name) != None
        else f"Error: Unknown function: {function_name}"
    )

    return {"role": "tool", "tool_call_id": tool_call_id, "content": result}


from collections.abc import Callable

function_map: dict[str, Callable[..., str]] = {
    "get_file_content": get_file_content,
    "get_files_info": get_files_info,
    "write_file": write_file,
    "run_python_file": run_python_file,
}
