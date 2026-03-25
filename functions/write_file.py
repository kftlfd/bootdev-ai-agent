import os

from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        workdir_abs = os.path.abspath(working_directory)
        target_abs = os.path.normpath(os.path.join(workdir_abs, file_path))

        if not os.path.commonpath([workdir_abs, target_abs]) == workdir_abs:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_abs):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_abs), exist_ok=True)

        with open(target_abs, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )

    except Exception:
        return f'Error: Failed to write to "{file_path}"'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write contents to file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file, relative to cwd",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Contents to write",
            ),
        },
    ),
)
