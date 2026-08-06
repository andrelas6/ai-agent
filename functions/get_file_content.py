import os

from functions.get_files_info import is_inside_dir


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        (is_inside, filepath, _) = is_inside_dir(working_directory, file_path)

        if not is_inside:
            return f'Error: Cannot read "{filepath}" as it is outside the permitted working directory'

        work_dir_abs = os.path.abspath(working_directory)
        file_path_abs = f"{work_dir_abs}/{file_path}"
        is_file = os.path.isfile(file_path_abs)

        if not is_file:
            return f'Error: File not found or is not a regular file: "{file_path}"'

        content = file_content(file_path_abs)

        return content
    except Exception as e:
        return f"Error: {e}"


def file_content(file_path: str) -> str:
    with open(file_path) as f:
        content = f.read(10000)
        if f.read(1):
            content += f'[...File "{file_path}" truncated at {10000} characters]'

    return content
