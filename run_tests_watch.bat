@echo off
REM Script to run pytest in watch mode
REM This will automatically re-run tests whenever you save changes to .py files

cd /d "%~dp0"
ptw --runner "pytest -v"
pause

