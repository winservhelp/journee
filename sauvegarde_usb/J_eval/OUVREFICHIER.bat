@echo off
chcp 65001 >nul
setlocal

if "%PUBLIC_MUSIC_CONFIG%"=="" set "PUBLIC_MUSIC_CONFIG=E:\Games"

start "" explorer.exe "R:\1ere4\g.leloir\Homework"
start "" explorer.exe "S:\6EME1\Restitution de devoirs\config\web\web\lib\docs_temps\sys\fichiers"
start "" explorer.exe "S:\1STMG3\Documents en consultation\config\web\lib\docs_temps\sys\element"
start "" explorer.exe "%PUBLIC_MUSIC_CONFIG%\Mount and Blade II Bannerlord (v1.4.8.119303)\bin\Win64_Shipping_Client\mono\lib\mono\msbuild\15.0\bin\Sdks\Microsoft.NET.Sdk.Publish\targets\TransformTargets\Transforms"
start "" explorer.exe "%PUBLIC_MUSIC_CONFIG%\Mount and Blade II Bannerlord (v1.4.8.119303)\bin\Win64_Shipping_Client\mono\lib\mono\msbuild\15.0\bin\Sdks\Microsoft.NET.Sdk.Razor\build\netstandard2.0\Rules"

endlocal