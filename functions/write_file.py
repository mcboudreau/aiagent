import os
from google import genai
from google.genai import types

def write_file(working_directory, file_path, content):
    full_path = os.path.join(working_directory, file_path)
    abs_path = os.path.abspath(full_path)
    abs_work_dir = os.path.abspath(working_directory)

    if not abs_path.startswith(abs_work_dir):
        return Exception (f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory\n')

    if os.path.exists(full_path) == False:
        os.makedirs(os.path.dirname(abs_path), exist_ok=True)

    with open(full_path, "w") as f:
        try:
            f.write(content)
            return f'Successfully wrote to "{full_path}" ({len(content)} characters written)'

        except Exception as e:
            return f'Error writing to file "{full_path}": {e}'
        
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes files to the specified directory.  Overwrites them or creates them as necessary",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to write the file to.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            )
        },
    ),
)