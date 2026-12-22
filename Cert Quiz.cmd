@echo off
rem Runs Cert Quiz from this clone. Needs Python 3.10+ (python.org); no packages.
where pyw >nul 2>nul && (start "" pyw -3 "%~dp0src\app.py" %* & exit /b)
start "" pythonw "%~dp0src\app.py" %*
