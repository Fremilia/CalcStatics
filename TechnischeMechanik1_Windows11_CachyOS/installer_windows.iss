#define MyAppName "Technische Mechanik 1 - Statik"
#define MyAppVersion "1.0.0"
#define MyAppExeName "TechnischeMechanik1.exe"

[Setup]
AppId={{BDA2F5E2-9B8B-4D58-9E4E-47FBB61AC001}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
DefaultDirName={autopf}\TechnischeMechanik1
DefaultGroupName={#MyAppName}
OutputDir=installer_output
OutputBaseFilename=TechnischeMechanik1-Setup
Compression=lzma
SolidCompression=yes
WizardStyle=modern

[Files]
Source: "dist\TechnischeMechanik1.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Desktop-Verknüpfung erstellen"; GroupDescription: "Zusätzliche Symbole:"
