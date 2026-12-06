@echo off
set CHROME=
if exist "%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe" set CHROME=%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe
if exist "%PROGRAMFILES%\Google\Chrome\Application\chrome.exe" set CHROME=%PROGRAMFILES%\Google\Chrome\Application\chrome.exe
if exist "%PROGRAMFILES(X86)%\Google\Chrome\Application\chrome.exe" set CHROME=%PROGRAMFILES(X86)%\Google\Chrome\Application\chrome.exe
if "%CHROME%"=="" (echo Chrome no encontrado & pause & exit /b)
set PORT=11436
for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":%PORT% " 2^>nul') do taskkill /PID %%a /F >nul 2>&1
pushd "%~dp0"
start /b "" python edcode_server.py %PORT%
popd
timeout /t 1 /nobreak >nul
start "" "%CHROME%" --app="http://localhost:%PORT%/eda.html" --window-size=1280,800 --window-position=120,60
