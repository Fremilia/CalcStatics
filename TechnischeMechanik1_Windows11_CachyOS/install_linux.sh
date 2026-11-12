#!/usr/bin/env bash
set -euo pipefail
APP_NAME="TechnischeMechanik1"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
BIN_SOURCE="$SCRIPT_DIR/dist/$APP_NAME"
BIN_DIR="$HOME/.local/bin"
APP_DIR="$HOME/.local/share/applications"
if [[ ! -x "$BIN_SOURCE" ]]; then echo "Programm nicht gefunden. Bitte zuerst ./build_linux.sh ausführen." >&2; exit 1; fi
mkdir -p "$BIN_DIR" "$APP_DIR"
install -m 755 "$BIN_SOURCE" "$BIN_DIR/$APP_NAME"
cat > "$APP_DIR/$APP_NAME.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Technische Mechanik 1 – Statik
Comment=Zentrales Kraftsystem in 2D
Exec=$BIN_DIR/$APP_NAME
Terminal=false
Categories=Education;Science;Engineering;
EOF
chmod 644 "$APP_DIR/$APP_NAME.desktop"
echo "Installiert unter $BIN_DIR/$APP_NAME"
