@echo off
setlocal
python -X utf8 sources\build.py Regular
if errorlevel 1 exit /b %errorlevel%
python -X utf8 sources\build.py Bold
if errorlevel 1 exit /b %errorlevel%
gftools builder sources\config.yaml
if errorlevel 1 exit /b %errorlevel%
echo Built source UFOs, TTFs, and WOFF2 files.
