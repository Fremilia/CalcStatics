@echo off
setlocal
py -3 -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m PyInstaller --noconfirm --clean TechnischeMechanik1.spec
echo.
echo Build-Ergebnis: dist\TechnischeMechanik1.exe
pause
