import os
from pathlib import Path

from openai.types.chat import (
    ChatCompletionFunctionToolParam,
    ChatCompletionToolUnionParam,
)


def is_inside_dir(work_dir: str, filepath: str) -> tuple[bool, str, str]:
    work_dir_abs = os.path.abspath(work_dir)
    full_path_target_directory = os.path.normpath(os.path.join(work_dir_abs, filepath))
    working_dir_commonpath = os.path.commonpath(
        [work_dir_abs, full_path_target_directory]
    )
    if working_dir_commonpath != work_dir_abs:
        return (False, filepath, full_path_target_directory)
    else:
        return (True, filepath, full_path_target_directory)


def validate_directories(
    working_directory: str, directory: str = ".", verbose=False
) -> tuple[str, str, str]:
    work_dir_abs = os.path.abspath(working_directory)
    if verbose:
        print(f"ARG: working_directory {working_directory}")
        print(f"Rwork dir {work_dir_abs}")
        print(f"ARG: directory {directory}")

    full_path_target_directory = os.path.normpath(os.path.join(work_dir_abs, directory))

    (result_inside_dir, checked_file_or_dir, fptd) = is_inside_dir(
        working_directory, directory
    )

    # if work_dir_abs != working_dir_common_path:
    if not result_inside_dir:
        return (
            f'Error: Cannot list "{checked_file_or_dir}" as it is outside the permitted working directory',
            "",
            directory,
        )

    if not Path(full_path_target_directory).is_dir():
        return (f'Error: "{directory}" is not a directory', "", directory)

    return (
        f'Success: "{full_path_target_directory}" is within the working directory',
        full_path_target_directory,
        directory,
    )


def get_files_info(working_directory: str, directory: str = ".", verbose=False) -> str:
    (result_validate, directory_abs, directory) = validate_directories(
        working_directory, directory, verbose
    )
    if not "Success" in result_validate:
        return get_result_str(f"Result for '{directory}' directory:", result_validate)

    items_in_directory: list[str] = list(
        map(
            lambda item: (
                f"- {item}: file_size={os.path.getsize(f'{directory_abs}/{item}')}, is_dir={os.path.isdir(f'{directory_abs}/{item}')}"
            ),
            os.listdir(directory_abs),
        )
    )
    files_info = "\n".join(items_in_directory)
    header = (
        f"Result for '{directory}' directory:"
        if directory != "."
        else "Result for current directory:"
    )

    return get_result_str(header, files_info)


def get_result_str(header: str, content: str) -> str:
    return f"{header}\n{content}"
