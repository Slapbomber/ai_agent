import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        dir_items = os.listdir(target_dir)
        file_data = []
        for item in dir_items:
            item_path = os.path.join(target_dir, item)
            item_size = os.path.getsize(item_path)
            item_is_dir = os.path.isdir(item_path)
            file_data.append(f"- {item}: file_size={item_size} bytes, is_dir={item_is_dir}")
        return "\n".join(file_data)

    
    except Exception as e:
        return f"Error: {e}"
    

    