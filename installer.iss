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
Filename: "{app}\LEDPegJump.exe"; Flags: nowait; Check: Reopen

[Code]
{ When the program itself starts this installer to update, it gives its
  number. Wait until it has closed, then open the new version. }
function OpenProcess(Access: Cardinal; Inherit: Boolean;
  Process: Cardinal): THandle; external 'OpenProcess@kernel32.dll stdcall';
function WaitForSingleObject(Handle: THandle;
  Milliseconds: Cardinal): Cardinal;
  external 'WaitForSingleObject@kernel32.dll stdcall';
function CloseHandle(Handle: THandle): Boolean;
  external 'CloseHandle@kernel32.dll stdcall';

function InitializeSetup: Boolean;
var
  Process: THandle;
begin
  Process := OpenProcess($100000, False,
    StrToIntDef(ExpandConstant('{param:WAITFOR|0}'), 0));
  if Process <> 0 then
  begin
    WaitForSingleObject(Process, 30000);
    CloseHandle(Process);
  end;
  Result := True;
end;

function Reopen: Boolean;
begin
  Result := WizardSilent and (ExpandConstant('{param:REOPEN|0}') = '1');
end;
