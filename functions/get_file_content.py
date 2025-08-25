import os

def get_file_content(working_directory, file_path):
    abs_working_directory = os.path.abspath(working_directory)
    path = os.path.abspath(os.path.join(working_directory, file_path))
    if not path.startswith(abs_working_directory):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        contents = ""
        with open(path, "r") as f:
            contents = f.read(10000)
        if os.path.getsize(path) > 10000:
            contents += f"[...File \"{file_path}\" truncated at 10000 characters]"
        return contents
    except Exception as e:
        return f"Error reading file: {e}"
