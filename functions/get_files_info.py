import os


def get_files_info(working_directory, directory="."):
    try:
        workdir = os.path.abspath(working_directory)

        target_dir = os.path.normpath(os.path.join(workdir, directory))

        valid_target_dir = os.path.commonpath([workdir, target_dir]) == workdir

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        results = []

        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item)
            size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            results.append(f"- {item}: file_size={size} bytes, is_dir={is_dir}")

        return "\n".join(results)
    except Exception:
        return f'Error: Cannot list "{directory}" in "{working_directory}"'
