import os
import subprocess
from typing import List

from google.genai import types


def run_python_file(working_directory, file_path, args: List[str] | None = None):
    try:
        workdir = os.path.abspath(working_directory)

        target_abs = os.path.normpath(os.path.join(workdir, file_path))

        valid_target_dir = os.path.commonpath([workdir, target_abs]) == workdir

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_abs):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_abs.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command: List[str] = ["python", target_abs]

        if args is not None:
            command.extend(args)

        try:
            result = subprocess.run(
                command,
                cwd=workdir,
                capture_output=True,
                text=True,
                timeout=30,
            )

            out = ""
            if not result.stdout and not result.stderr:
                out = "No output produced"
            if result.stdout:
                out = "STDOUT: " + result.stdout
            if result.stderr:
                if out:
                    out += "\n"
                out += "STDERR: " + result.stderr

            return f"Process exited with code {result.returncode}\n{out}"
        except Exception as e:
            return f"Error: executing Python file: {e}"

    except Exception:
        return f'Error: Failed to execute "{file_path}"'


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run Python script",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to .py file, relative to cwd",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional argument to pass to the Python file.",
                ),
                description="List of optional arguments to pass to the Python file.",
            ),
        },
    ),
)
