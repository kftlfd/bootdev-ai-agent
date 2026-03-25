import os

from google.genai import types

import config


def get_file_content(working_directory, file_path):
    try:
        workdir_abs = os.path.abspath(working_directory)
        target_abs = os.path.normpath(os.path.join(workdir_abs, file_path))

        if not os.path.commonpath([workdir_abs, target_abs]) == workdir_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_abs):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_abs) as f:
            file_content = f.read(config.MAX_CHARS)

            # After reading the first MAX_CHARS...
            if f.read(1):
                file_content += f'[...File "{file_path}" truncated at {config.MAX_CHARS} characters]'

            return file_content
    except Exception:
        return f'Error: Cannot read "{file_path}"'


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read file contents",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file, relative to current working directory",
            ),
        },
    ),
)
