import os, subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a specified python file in the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to a specified file to run, which is inside the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="List of arguments for specifying what the python files function will do",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Invidual arguments inside the args list, specifying how to run the python file"
                ),
            )
        },
    ),
)

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
    
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]
        if args is not None:
            command.extend(args)

        output = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
        output_parts = []
        if output.returncode != 0:
            output_parts.append(f"Process exited with code {output.returncode}")
        if output.stdout:
            output_parts.append(f"STDOUT: {output.stdout}")
        if output.stderr:
            output_parts.append(f"STDERR: {output.stderr}")
        if not output.stdout and not output.stderr:
            output_parts.append("No output produced")
        return "\n".join(output_parts)
        

    except Exception as e:
        return f"Error: executing Python file: {e}"