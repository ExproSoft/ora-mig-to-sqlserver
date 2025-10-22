@echo off
echo Starting HTTP server for C4 Architecture Documentation...
echo.
echo Open your browser and navigate to:
echo http://localhost:8000/docs/index.html
echo.
echo Press Ctrl+C to stop the server.
echo.
cd /d %~dp0
python -m http.server 8000
pause