import os, subprocess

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