#!/usr/bin/env bash
set -euo pipefail
# Auf CachyOS/Arch ein virtuelles Environment verwenden (PEP 668).
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m PyInstaller --noconfirm --clean TechnischeMechanik1.spec
echo "Build-Ergebnis: dist/TechnischeMechanik1"
