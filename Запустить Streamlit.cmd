@echo off
setlocal
cd /d "%~dp0"
if exist "..\SteamPromise\appdeps\streamlit" set "PYTHONPATH=%~dp0..\SteamPromise\appdeps"
set "PYTHONUTF8=1"
where py >nul 2>&1 && (set "PY=py") || (set "PY=python")
%PY% -m streamlit run app_v3.py --global.developmentMode=false --server.address=127.0.0.1 --server.port=8501 --server.headless=false --browser.serverAddress=127.0.0.1 --browser.gatherUsageStats=false --server.fileWatcherType=none
if errorlevel 1 pause
