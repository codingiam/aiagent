import os

def get_files_info(working_directory, directory="."):
    abs_working_directory = os.path.abspath(working_directory)
    path = os.path.abspath(os.path.join(working_directory, directory))
    if not path.startswith(abs_working_directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(path):
        return f'Error: "{directory}" is not a directory'
    try:
        contents = []
        tree = os.listdir(path)
        for entry in tree:
            file = os.path.join(path, entry)
            contents.append(f"- {entry}: file_size={os.path.getsize(file)} bytes, is_dir={os.path.isdir(file)}")
        return "\n".join(contents)
    except Exception as e:
        return f"Error listing files: {e}"
