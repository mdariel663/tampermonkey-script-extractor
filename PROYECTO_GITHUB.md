# Proyecto de Exportación de Scripts de Tampermonkey

Este directorio contiene:

## 📁 Archivos

1. **extract_tampermonkey.py** - Script principal que extrae scripts de Tampermonkey
2. **init_github_repo.sh** - Script automatizado para subir a GitHub
3. **EXTRACTOR_README.md** - Documentación del extractor

## 📂 Directorios

- **tampermonkey_scripts_export/** - Scripts extraídos y organizados
  - README.md - Documentación de los scripts
  - scripts_index.json - Metadatos en formato JSON
  - ytnn7eey.default-release/ - Scripts del perfil principal

## 🚀 Cómo subir a GitHub

### Opción 1: Usando el script automatizado

```bash
cd /home/mario
bash init_github_repo.sh
```

### Opción 2: Manualmente

1. **Crear repositorio en GitHub**
   - Ve a https://github.com/new
   - Crea un nuevo repositorio (ej: "tampermonkey-scripts")
   - NO inicialices con README (ya tenemos uno)

2. **Subir el proyecto de scripts**
   ```bash
   cd /home/mario/tampermonkey_scripts_export
   git remote add origin https://github.com/TU_USUARIO/tampermonkey-scripts.git
   git push -u origin main
   ```

3. **(Opcional) Subir también el extractor**
   ```bash
   cd /home/mario
   git init
   git add extract_tampermonkey.py init_github_repo.sh EXTRACTOR_README.md
   git commit -m "Agregar extractor de scripts de Tampermonkey"
   git remote add origin https://github.com/TU_USUARIO/tampermonkey-script-extractor.git
   git push -u origin main
   ```

## 📊 Scripts extraídos

Total: **6 scripts**

### Perfil: ytnn7eey.default-release

1. **Enhancer for YouTube** (260 KB)
   - Mejorador de YouTube con múltiples características
   - Soporte multiidioma

2. **Instagram mobile on Desktop** (972 bytes)
   - Usa versión móvil de Instagram en Desktop

3. **Firefox macOS High Sierra Fixed** (8.2 KB)
   - Fix para User Agent en macOS High Sierra

4. **WhatsApp UI Enhance** (894 bytes)
   - Modo oscuro para WhatsApp Web

5. **Blur WhatsApp Chats** (4.1 KB)
   - Difumina chats inactivos

6. **Enzona Auto-Login Helper** (5.8 KB)
   - ⚠️ Contiene credenciales - REVISAR antes de subir

## ⚠️ IMPORTANTE

El script **"Enzona Auto-Login Helper"** contiene credenciales en texto plano. Debes:
1. Revisar y editar este script antes de subir
2. O eliminarlo del repositorio:
   ```bash
   rm "tampermonkey_scripts_export/ytnn7eey.default-release/06_Enzona Auto-Login Helper.user.js"
   git add -A
   git commit -m "Remove script with credentials"
   ```

## 🔄 Uso futuro

Para extraer scripts nuevamente en el futuro:

```bash
# Extraer
python3 extract_tampermonkey.py

# (Opcional) Actualizar repositorio
cd tampermonkey_scripts_export
git add .
git commit -m "Update scripts"
git push
```

## 📝 Más información

- Ver `EXTRACTOR_README.md` para documentación completa del extractor
- Ver `tampermonkey_scripts_export/README.md` para documentación de los scripts extraídos
- Ver `tampermonkey_scripts_export/scripts_index.json` para metadatos detallados
