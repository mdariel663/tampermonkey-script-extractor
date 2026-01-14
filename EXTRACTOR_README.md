# Extractor de Scripts de Tampermonkey

Script en Python para extraer automáticamente todos los scripts de Tampermonkey de los perfiles de Firefox y generar un proyecto listo para subir a GitHub.

## 📋 Características

- ✅ Busca automáticamente todos los perfiles de Firefox
- ✅ Extrae scripts de Tampermonkey de cada perfil
- ✅ Genera nombres descriptivos para los scripts
- ✅ Crea un README.md con información de todos los scripts
- ✅ Genera un índice JSON con metadatos completos
- ✅ Organiza scripts por perfil de Firefox
- ✅ Incluye archivo .gitignore

## 🚀 Uso Rápido

### 1. Ejecutar el extractor

```bash
python3 extract_tampermonkey.py
```

Esto creará un directorio `tampermonkey_scripts_export/` con todos los scripts extraídos.

### 2. Inicializar y subir a GitHub

```bash
bash init_github_repo.sh
```

Este script automatiza todo el proceso de:
- Inicializar repositorio Git
- Crear el primer commit
- Crear repositorio en GitHub (usando GitHub CLI)
- Subir los archivos

## 📁 Estructura del Proyecto

```
tampermonkey_scripts_export/
├── .gitignore
├── README.md                    # Documentación de los scripts extraídos
├── scripts_index.json          # Índice con metadatos de todos los scripts
└── <nombre-perfil>/
    ├── 01_Nombre_Script.user.js
    ├── 02_Otro_Script.user.js
    └── ...
```

## 📝 Requisitos

- Python 3.6+
- Firefox con Tampermonkey instalado
- Git (opcional, para subir a GitHub)
- GitHub CLI (opcional, para crear repositorios automáticamente)

## 🔧 Instalación

No requiere instalación. Simplemente descarga el script y ejecútalo:

```bash
# Descargar
wget https://github.com/usuario/repo/raw/main/extract_tampermonkey.py

# Dar permisos de ejecución (opcional)
chmod +x extract_tampermonkey.py

# Ejecutar
python3 extract_tampermonkey.py
```

## 🛠️ Cómo Funciona

1. **Búsqueda de perfiles:** Busca todos los perfiles de Firefox en `~/.mozilla/firefox/`
2. **Localización de scripts:** Busca archivos de Tampermonkey en el almacenamiento IndexedDB
3. **Extracción de metadatos:** Lee el encabezado de cada script (`// ==UserScript==`)
4. **Renombrado:** Crea nombres descriptivos basados en el campo `@name`
5. **Generación de documentación:** Crea README.md y scripts_index.json

## 📊 Ejemplo de Salida

```
============================================================
Extractor de Scripts de Tampermonkey de Firefox
============================================================

Perfiles encontrados: 2

Procesando perfil: ytnn7eey.default-release
  ✓ Enhancer for YouTube™: New Layout, Video Downloader, and More Features
  ✓ Instagram mobile on Desktop
  ✓ Firefox macOS High Sierra Fixed
  ✓ WhatsApp UI Enhance
  ✓ Blur WhatsApp Chats
  ✓ Enzona Auto-Login Helper
  Total scripts en ytnn7eey.default-release: 6

Procesando perfil: 5rfjse7f.default
No se encontraron scripts de Tampermonkey en 5rfjse7f.default

============================================================
Total de scripts extraídos: 6
============================================================
```

## 🔐 Seguridad

- Los scripts se copian sin modificaciones del almacenamiento de Firefox
- No se modifican los archivos originales
- Los scripts contienen credenciales están incluidos tal cual (revisa antes de subir a GitHub público)

## ⚠️ Advertencias

- Revisa los scripts antes de subirlos a un repositorio público
- Algunos scripts pueden contener credenciales o información sensible
- Usa el `scripts_index.json` para identificar rápidamente scripts con información sensible

## 🤝 Contribuciones

Las contribuciones son bienvenidas! Si encuentras algún bug o tienes una sugerencia:

1. Abre un issue describiendo el problema
2. Haz un fork del repositorio
3. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
4. Haz commit de tus cambios (`git commit -m 'Add some AmazingFeature'`)
5. Push a la rama (`git push origin feature/AmazingFeature`)
6. Abre un Pull Request

## 📄 Licencia

Este script está bajo la Licencia MIT. Ver el archivo [LICENSE](LICENSE) para más detalles.

## 👤 Autor

**Tu Nombre**
- GitHub: [@usuario](https://github.com/usuario)

## 🙏 Agradecimientos

- Inspirado en la necesidad de hacer backup de scripts de Tampermonkey
- Gracias a la comunidad de Firefox y Tampermonkey

---

⚠️ **Nota:** Los scripts extraídos tienen sus propias licencias especificadas en sus metadatos. Respeta siempre los derechos de autor de los autores originales.
