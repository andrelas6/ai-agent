import os
import subprocess

from functions.get_files_info import is_inside_dir


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        return run_python_file_inner(working_directory, file_path, args)

    except Exception as e:
        return f"Error: executing Python file: {e}"


def run_python_file_inner(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    (is_inside, _, full_path_target) = is_inside_dir(working_directory, file_path)

    if not is_inside:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(full_path_target):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if not full_path_target.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", full_path_target]
    if args != None:
        command.extend(args)

    abs_work_dir = os.path.abspath(working_directory)
    completed_process = subprocess.run(
        command,
        check=True,
        cwd=abs_work_dir,
        capture_output=True,
        text=True,
        timeout=30,
    )

    output_str = ""
    if completed_process.returncode != 0:
        output_str += f"Process excited with code {completed_process.returncode}"

    if completed_process.stderr == None and completed_process.stdout == None:
        output_str += "No output produced"

    if len(completed_process.stdout) > 0:
        output_str += f"STDOUT: {completed_process.stdout}"

    if (len(completed_process.stderr)) > 0:
        output_str += f"STDERR: {completed_process.stderr}"

    return output_str
