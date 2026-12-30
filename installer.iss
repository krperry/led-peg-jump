; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{32861B3D-F0F9-4F29-9863-DB97E14B308E}
AppName=LED Peg Jump
AppVersion={#AppVersion}
AppVerName=LED Peg Jump {#AppVersion}
DefaultDirName={autopf}\LED Peg Jump
DefaultGroupName=LED Peg Jump
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDPegJumpSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDPegJump.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDPegJump\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Peg Jump"; Filename: "{app}\LEDPegJump.exe"
Name: "{autodesktop}\LED Peg Jump"; Filename: "{app}\LEDPegJump.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDPegJump.exe"; Description: "&Play LED Peg Jump now"; Flags: nowait postinstall skipifsilent
