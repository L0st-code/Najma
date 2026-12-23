@echo off
setlocal
python -X utf8 sources\build.py Regular
if errorlevel 1 exit /b %errorlevel%
python -X utf8 sources\build.py Bold
if errorlevel 1 exit /b %errorlevel%
copy /Y out\Najma-Regular.ttf fonts\ttf\Najma-Regular.ttf >nul
if errorlevel 1 exit /b %errorlevel%
copy /Y out\Najma-Bold.ttf fonts\ttf\Najma-Bold.ttf >nul
if errorlevel 1 exit /b %errorlevel%
copy /Y out\Najma-Regular.woff2 fonts\webfonts\Najma-Regular.woff2 >nul
if errorlevel 1 exit /b %errorlevel%
copy /Y out\Najma-Bold.woff2 fonts\webfonts\Najma-Bold.woff2 >nul
if errorlevel 1 exit /b %errorlevel%
echo Built and updated TTF and WOFF2 files.
