import os
import subprocess
from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):

    full_path = os.path.join(working_directory, file_path)
    abs_path = os.path.abspath(full_path)
    abs_work_dir = os.path.abspath(working_directory)

    if not abs_path.startswith(abs_work_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory\n'

    if os.path.exists(full_path) == False:
        return f'Error: File "{file_path}" not found.'
    
    if not full_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        sub_commands = ["python3", file_path]
        if len(args) > 0:
            sub_commands.extend(args)

        result = subprocess.run(
            sub_commands,
            cwd=working_directory,
            capture_output=True,
            timeout=30,
            text=True
        )

        output = []
        if result.stdout:
            output.append(f'STDOUT: {result.stdout}\n')
        if result.stderr:
            output.append(f'STDERR: {result.stderr}\n')
        if result.returncode != 0:
            output.append(f'Process exited with code {result.returncode}.\n')
        if len(output) < 1:
            output.append("No output produced.")        
    
        return "\n".join(output)

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes Python files in the specified directory along with any arguments passed to it.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative the working directory.",
            ),
        },
    ),
)