import os

from functions.get_files_info import is_inside_dir


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        return write_file_inner(working_directory, file_path, content)
    except Exception as e:
        return f"Error: {e}"


def write_file_inner(working_directory: str, file_path: str, content: str) -> str:
    (is_inside, _, full_path_target) = is_inside_dir(working_directory, file_path)

    if not is_inside:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(full_path_target):
        f'Error: Cannot write to "{file_path}" as it is a directory'

    parent_dir = os.path.dirname(full_path_target)
    os.makedirs(parent_dir, exist_ok=True)

    return write(full_path_target, content)


def write(file_path: str, content: str) -> str:
    with open(file_path, mode="w") as f:
        f.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
