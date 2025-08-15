import os
from google import genai
from google.genai import types

def get_files_info(working_directory, directory="."):
    
    full_path = os.path.join(working_directory, directory)
    abs_path = os.path.abspath(full_path)
    abs_work_dir = os.path.abspath(working_directory)


    if not abs_path.startswith(abs_work_dir):
        return Exception (f'Error: Cannot list "{directory}" as it is outside the permitted working directory\n')

    if os.path.isdir(full_path) == False:
        return Exception (f'Error: "{directory}" is not a directory\n')

    dir_list = os.listdir(full_path)
    return_string = ""

    for i in dir_list:
        check_path = os.path.join(full_path,i)
        if i.startswith("__"):
            pass
        elif os.path.isfile(check_path) == True:
            return_string += (f" - {i}: file_size={os.path.getsize(check_path)} bytes, is_dir=False\n")
        elif os.path.isdir(os.path.join(check_path)) == True:
            return_string += (f" - {i}: file_size={os.path.getsize(check_path)} bytes, is_dir=True\n")
  
    return return_string

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

