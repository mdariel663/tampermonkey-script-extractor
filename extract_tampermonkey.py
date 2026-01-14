#!/usr/bin/env python3
"""
Extractor de Scripts de Tampermonkey de Firefox
Extrae automáticamente todos los scripts de Tampermonkey de todos los perfiles de Firefox
"""

import os
import sqlite3
import json
import shutil
from pathlib import Path
from datetime import datetime


class TampermonkeyExtractor:
    def __init__(self):
        self.mozilla_base = Path.home() / ".mozilla" / "firefox"
        self.output_base = Path.home() / "tampermonkey_scripts_export"
        self.scripts_data = []
        self.total_scripts = 0

    def find_firefox_profiles(self):
        """Encuentra todos los perfiles de Firefox"""
        profiles = []
        if not self.mozilla_base.exists():
            print(f"No se encontró el directorio de Firefox: {self.mozilla_base}")
            return profiles

        for profile_dir in self.mozilla_base.iterdir():
            if (
                profile_dir.is_dir()
                and "default" in profile_dir.name
                or "release" in profile_dir.name
            ):
                profiles.append(profile_dir)

        return profiles

    def find_tampermonkey_storage(self, profile_path):
        """Busca el directorio de almacenamiento de Tampermonkey"""
        storage_path = profile_path / "storage" / "default"

        if not storage_path.exists():
            return []

        tampermonkey_dirs = []

        for ext_dir in storage_path.iterdir():
            if ext_dir.is_dir() and ext_dir.name.startswith("moz-extension+++"):
                idb_dir = ext_dir / "idb"

                if idb_dir.exists():
                    for files_subdir in idb_dir.iterdir():
                        if files_subdir.is_dir() and files_subdir.name.endswith(
                            ".files"
                        ):
                            # Verificar si contiene scripts de Tampermonkey
                            if self.has_tampermonkey_scripts(files_subdir):
                                tampermonkey_dirs.append(files_subdir)

        return tampermonkey_dirs

    def has_tampermonkey_scripts(self, files_dir):
        """Verifica si el directorio contiene scripts de Tampermonkey"""
        try:
            for f in files_dir.iterdir():
                if f.is_file() and f.name.isdigit():
                    try:
                        with open(f, "r", encoding="utf-8", errors="ignore") as file:
                            content = file.read(1000)
                            if "UserScript" in content or "@name" in content:
                                return True
                    except:
                        pass
            return False
        except:
            return False

    def extract_script_info(self, script_file):
        """Extrae información básica del script"""
        try:
            with open(script_file, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()

            info = {
                "name": "Unknown Script",
                "namespace": "",
                "version": "",
                "description": "",
                "author": "",
                "match": [],
                "grant": [],
            }

            lines = content.split("\n")
            in_header = False

            for line in lines:
                line = line.strip()

                if "// ==UserScript==" in line:
                    in_header = True
                elif "// ==/UserScript==" in line:
                    break
                elif in_header and line.startswith("// @"):
                    parts = line[4:].split(" ", 1)
                    if len(parts) >= 2:
                        key = parts[0]
                        value = parts[1].strip()

                        if key == "name":
                            info["name"] = value
                        elif key == "namespace":
                            info["namespace"] = value
                        elif key == "version":
                            info["version"] = value
                        elif key == "description":
                            info["description"] = value
                        elif key == "author":
                            info["author"] = value
                        elif key == "match":
                            info["match"].append(value)
                        elif key == "grant":
                            info["grant"].append(value)

            info["filename"] = script_file.name
            info["size"] = os.path.getsize(script_file)
            info["content"] = content

            return info

        except Exception as e:
            print(f"Error leyendo {script_file}: {e}")
            return None

    def extract_scripts_from_profile(self, profile_path, profile_name):
        """Extrae scripts de un perfil específico"""
        files_paths = self.find_tampermonkey_storage(profile_path)

        if not files_paths:
            print(f"No se encontraron scripts de Tampermonkey en {profile_name}")
            return

        profile_output = self.output_base / profile_name
        profile_output.mkdir(parents=True, exist_ok=True)

        scripts_count = 0

        for files_path in files_paths:
            for script_file in files_path.iterdir():
                if script_file.is_file():
                    script_info = self.extract_script_info(script_file)

                    if script_info:
                        safe_name = self.sanitize_filename(script_info["name"])
                        new_filename = f"{scripts_count + 1:02d}_{safe_name}.user.js"

                        dest_file = profile_output / new_filename

                        shutil.copy2(script_file, dest_file)

                        script_info["original_file"] = script_file.name
                        script_info["new_file"] = new_filename
                        script_info["profile"] = profile_name
                        script_info["source_path"] = str(files_path.parent.parent)

                        self.scripts_data.append(script_info)
                        scripts_count += 1
                        self.total_scripts += 1

                        print(f"  ✓ {script_info['name']}")

        print(f"  Total scripts en {profile_name}: {scripts_count}")

    def sanitize_filename(self, name):
        """Limpia el nombre para usar como archivo"""
        name = name.replace("™", "")
        name = name.replace(":", "")
        name = name.replace("/", "")
        name = name.replace("\\", "")
        name = name.replace("*", "")
        name = name.replace("?", "")
        name = name.replace('"', "")
        name = name.replace("<", "")
        name = name.replace(">", "")
        name = name.replace("|", "")
        name = name.strip()

        if len(name) > 100:
            name = name[:100]

        return name or "unnamed_script"

    def generate_readme(self):
        """Genera el archivo README.md"""
        readme_content = f"""# Tampermonkey Scripts Export

Fecha de exportación: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Resumen

- **Total de scripts extraídos:** {self.total_scripts}
- **Perfiles procesados:** {len(set(s["profile"] for s in self.scripts_data))}

## Scripts por Perfil

"""

        profiles = {}
        for script in self.scripts_data:
            profile = script["profile"]
            if profile not in profiles:
                profiles[profile] = []
            profiles[profile].append(script)

        for profile_name, scripts in profiles.items():
            readme_content += f"### {profile_name}\n\n"
            readme_content += f"**Scripts:** {len(scripts)}\n\n"

            for script in scripts:
                readme_content += f"#### {script['name']}\n\n"
                readme_content += f"- **Archivo:** `{script['new_file']}`\n"
                readme_content += f"- **Tamaño:** {script['size']} bytes\n"
                if script["version"]:
                    readme_content += f"- **Versión:** {script['version']}\n"
                if script["author"]:
                    readme_content += f"- **Autor:** {script['author']}\n"
                if script["description"]:
                    readme_content += f"- **Descripción:** {script['description']}\n"
                if script["match"]:
                    readme_content += f"- **URLs:** {len(script['match'])} pattern(s)\n"
                readme_content += "\n"

            readme_content += "\n"

        readme_content += """
## Información

Este proyecto contiene scripts de Tampermonkey extraídos automáticamente de los perfiles de Firefox.

### Uso

Los scripts están organizados por perfil de Firefox en directorios separados. Puedes importarlos directamente en Tampermonkey:

1. Abre el panel de Tampermonkey
2. Ve a "Gestión de scripts" (Dashboard)
3. Usa el botón "+"
4. Pega el contenido del script que desees importar

### Notas

- Los archivos se han copiado sin modificaciones del almacenamiento de Firefox
- Cada script mantiene sus metadatos originales
- Si necesitas editar un script, haz una copia primero

### Extracción

Los scripts se extrajeron automáticamente utilizando el script Python `extract_tampermonkey.py`.

## Licencia

Cada script tiene su propia licencia especificada en sus metadatos.
"""

        readme_path = self.output_base / "README.md"
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(readme_content)

        print(f"\n✓ README generado en: {readme_path}")

    def generate_json_index(self):
        """Genera un archivo JSON con el índice de scripts"""
        json_path = self.output_base / "scripts_index.json"

        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(self.scripts_data, f, indent=2, ensure_ascii=False)

        print(f"✓ Índice JSON generado en: {json_path}")

    def create_gitignore(self):
        """Crea un archivo .gitignore"""
        gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
"""

        gitignore_path = self.output_base / ".gitignore"
        with open(gitignore_path, "w") as f:
            f.write(gitignore_content)

        print(f"✓ .gitignore creado")

    def extract_all(self):
        """Ejecuta el proceso completo de extracción"""
        print("=" * 60)
        print("Extractor de Scripts de Tampermonkey de Firefox")
        print("=" * 60)
        print()

        profiles = self.find_firefox_profiles()

        if not profiles:
            print("No se encontraron perfiles de Firefox")
            return

        print(f"Perfiles encontrados: {len(profiles)}")
        print()

        self.output_base.mkdir(parents=True, exist_ok=True)

        for profile_path in profiles:
            profile_name = profile_path.name
            print(f"Procesando perfil: {profile_name}")
            self.extract_scripts_from_profile(profile_path, profile_name)
            print()

        if self.total_scripts > 0:
            print("=" * 60)
            print(f"Total de scripts extraídos: {self.total_scripts}")
            print("=" * 60)
            print()

            self.generate_readme()
            self.generate_json_index()
            self.create_gitignore()

            print(f"\n✓ Todos los scripts guardados en: {self.output_base}")
            print("\nPara subir a GitHub:")
            print(f"  cd {self.output_base}")
            print("  git init")
            print("  git add .")
            print("  git commit -m 'Export scripts de Tampermonkey'")
            print("  git remote add origin <tu-repositorio>")
            print("  git push -u origin main")
        else:
            print("No se encontraron scripts de Tampermonkey")


def main():
    extractor = TampermonkeyExtractor()
    extractor.extract_all()


if __name__ == "__main__":
    main()
