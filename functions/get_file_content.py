import os
from config import MAX_CHARS
from google import genai
from google.genai import types

def get_file_content(working_directory, file_path):
    full_path = os.path.join(working_directory, file_path)
    abs_path = os.path.abspath(full_path)
    abs_work_dir = os.path.abspath(working_directory)


    if not abs_path.startswith(abs_work_dir):
        return Exception (f'Error: Cannot read "{file_path}" as it is outside the permitted working directory\n')

    if os.path.isfile(full_path) == False:
        return Exception (f'Error: File not found or is not a regular file: "{file_path}"\n')
    
    with open(full_path, "r") as f:
        file_content = f.read()
 
        if len(file_content) <= 10000:
            file_content_string = file_content
        else:
            file_content_string = file_content + f'\n\n [...File "{full_path}" truncated at 10000 characters]'

    return file_content_string

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads files in the specified directory along with their sizes, truncated at {MAX_CHARS} characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to write the file to.",
            ),
        },
    ),
)