import os
from agent.tools.bases import BaseTool


class ListFilesTool(BaseTool):
    name = "list_files_in_dir"
    description = "Lista los archivos en un directorio dado (por defecto el actual)."
    parameters = {
        "type": "object",
        "properties": {
            "directory": {
                "type": "string",
                "description": "Ruta del directorio. Por defecto '.'",
            }
        },
        "required": [],
    }

    def run(self, directory: str = ".") -> str:
        try:
            files = os.listdir(directory)
            return "\n".join(files) if files else "Directorio vacío."
        except Exception as e:
            return f"Error: {e}"


class ReadFileTool(BaseTool):
    name = "read_file"
    description = "Lee el contenido de un archivo."
    parameters = {
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Ruta del archivo a leer.",
            }
        },
        "required": ["path"],
    }

    def run(self, path: str) -> str:
        try:
            with open(path, encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            return f"Error al leer '{path}': {e}"


class EditFileTool(BaseTool):
    name = "edit_file"
    description = (
        "Edita un archivo reemplazando prev_text por new_text. "
        "Si el archivo no existe, lo crea con new_text."
    )
    parameters = {
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Ruta del archivo.",
            },
            "prev_text": {
                "type": "string",
                "description": "Texto a reemplazar. Vacío para archivos nuevos.",
            },
            "new_text": {
                "type": "string",
                "description": "Texto nuevo.",
            },
        },
        "required": ["path", "new_text"],
    }

    def run(self, path: str, new_text: str, prev_text: str = "") -> str:
        try:
            if os.path.exists(path) and prev_text:
                with open(path, encoding="utf-8") as f:
                    content = f.read()
                if prev_text not in content:
                    return f"Texto no encontrado en '{path}'."
                content = content.replace(prev_text, new_text)
            else:
                dir_name = os.path.dirname(path)
                if dir_name:
                    os.makedirs(dir_name, exist_ok=True)
                content = new_text

            with open(path, "w", encoding="utf-8") as f:
                f.write(content)

            action = "editado" if prev_text else "creado"
            return f"Archivo '{path}' {action} exitosamente."
        except Exception as e:
            return f"Error al editar '{path}': {e}"