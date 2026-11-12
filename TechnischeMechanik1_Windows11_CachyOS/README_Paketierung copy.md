# Technische Mechanik 1 – Paketierung für Windows 11 und CachyOS

## Windows 11
1. Python 3 (64-bit) installieren und beim Setup PATH aktivieren.
2. `build_windows.bat` ausführen. Ergebnis: `dist\TechnischeMechanik1.exe`.
3. Für einen Installationsassistenten Inno Setup installieren und `installer_windows.iss` kompilieren.

## CachyOS (Arch-basiert)
1. Sicherstellen, dass Python und venv verfügbar sind (üblicherweise `sudo pacman -S python`).
2. `chmod +x build_linux.sh install_linux.sh` ausführen, falls nötig.
3. `./build_linux.sh` ausführen. Das Skript verwendet eine virtuelle Umgebung, damit pip nicht das systemverwaltete Python verändert.
4. `./install_linux.sh` installiert in `~/.local/bin` und erstellt einen Desktop-Eintrag.

## Hinweise
- Windows- und Linux-Build jeweils auf dem jeweiligen Betriebssystem erstellen.
- Warnungsdialoge wurden auf Tkinter umgestellt, statt `ctypes.windll` zu verwenden.
- Der Schriftpfad funktioniert im Quellcode und im PyInstaller-Bundle.
- Dies ist eine vorbereitete Build-Konfiguration, kein bestätigter erfolgreicher Build. Auf beiden Systemen testen.
- Auf CachyOS kann eine grafische Sitzung sowie eine passende Tk-Installation erforderlich sein.
- Prüfe vor Weitergabe die Lizenz der mitgelieferten Schriftarten.
