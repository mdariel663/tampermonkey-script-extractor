#!/bin/bash
# Script para inicializar repositorio Git y subir a GitHub

set -e  # Terminar si hay algún error

# Colores para output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Directorio del proyecto
PROJECT_DIR="$HOME/tampermonkey_scripts_export"
cd "$PROJECT_DIR"

echo -e "${BLUE}============================================${NC}"
echo -e "${BLUE}  Inicialización de Repositorio Git${NC}"
echo -e "${BLUE}============================================${NC}"
echo ""

# Verificar si ya es un repositorio git
if [ -d ".git" ]; then
    echo -e "${YELLOW}⚠ Este directorio ya es un repositorio Git${NC}"
    read -p "¿Deseas continuar y recrearlo? (s/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Ss]$ ]]; then
        exit 1
    fi
    rm -rf .git
fi

# Inicializar repositorio
echo -e "${GREEN}1. Inicializando repositorio Git...${NC}"
git init

# Configurar usuario (solicitar si no está configurado)
if ! git config user.name > /dev/null 2>&1; then
    echo -e "${YELLOW}⚠ Git no está configurado${NC}"
    read -p "Ingresa tu nombre de usuario Git: " git_name
    git config user.name "$git_name"
fi

if ! git config user.email > /dev/null 2>&1; then
    read -p "Ingresa tu email de usuario Git: " git_email
    git config user.email "$git_email"
fi

# Crear branch main (más moderno que master)
git checkout -b main 2>/dev/null || git branch -M main

# Agregar archivos
echo -e "${GREEN}2. Agregando archivos al staging...${NC}"
git add .

# Verificar cambios
changes=$(git status --porcelain | wc -l)
if [ "$changes" -eq 0 ]; then
    echo -e "${RED}❌ No hay cambios para commitear${NC}"
    exit 1
fi

# Commit
echo -e "${GREEN}3. Creando commit inicial...${NC}"
git commit -m "Export scripts de Tampermonkey desde Firefox

- Extraídos: 6 scripts
- Perfiles: ytnn7eey.default-release
- Fecha: $(date '+%Y-%m-%d %H:%M:%S')"

# Crear repositorio en GitHub (opcional)
echo ""
echo -e "${BLUE}============================================${NC}"
echo -e "${BLUE}  Subir a GitHub${NC}"
echo -e "${BLUE}============================================${NC}"
echo ""

read -p "¿Deseas crear un repositorio nuevo en GitHub y subirlo? (s/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Ss]$ ]]; then
    # Verificar si gh está instalado
    if command -v gh &> /dev/null; then
        echo -e "${GREEN}Usando GitHub CLI...${NC}"
        
        read -p "Nombre del repositorio (ej: tampermonkey-scripts): " repo_name
        if [ -z "$repo_name" ]; then
            repo_name="tampermonkey-scripts"
        fi
        
        read -p "Descripción del repositorio: " repo_desc
        if [ -z "$repo_desc" ]; then
            repo_desc="Scripts de Tampermonkey exportados desde Firefox"
        fi
        
        # Crear repositorio
        gh repo create "$repo_name" --public --description "$repo_desc" --source=. --push
        
        echo -e "${GREEN}✓ Repositorio creado y subido exitosamente${NC}"
        echo ""
        gh repo view --web
    else
        echo -e "${YELLOW}⚠ GitHub CLI no está instalado${NC}"
        echo ""
        echo "Para subir manualmente a GitHub, sigue estos pasos:"
        echo ""
        echo "1. Crea un repositorio nuevo en GitHub:"
        echo "   Visita: https://github.com/new"
        echo ""
        echo "2. Copia la URL del repositorio"
        echo ""
        read -p "Ingresa la URL del repositorio (ej: https://github.com/usuario/repo.git): " repo_url
        
        if [ -n "$repo_url" ]; then
            echo -e "${GREEN}4. Conectando remoto...${NC}"
            git remote add origin "$repo_url"
            
            echo -e "${GREEN}5. Subiendo a GitHub...${NC}"
            git push -u origin main
            
            echo -e "${GREEN}✓ Subido exitosamente!${NC}"
        fi
    fi
else
    echo -e "${YELLOW}Repositoritorio listo para subir cuando lo desees${NC}"
    echo ""
    echo "Para subir más tarde, usa:"
    echo "  cd $PROJECT_DIR"
    echo "  git remote add origin <tu-repositorio>"
    echo "  git push -u origin main"
fi

echo ""
echo -e "${GREEN}============================================${NC}"
echo -e "${GREEN}  ✨ Proceso completado ✨${NC}"
echo -e "${GREEN}============================================${NC}"
