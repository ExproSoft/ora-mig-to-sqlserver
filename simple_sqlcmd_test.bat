@echo off
cd /d D:\study\ai\ora-mig-to-sqlserver
echo Testing basic sqlcmd connection...
sqlcmd -S win-web-02 -d WIMS_AT -U sa -P "gci;0-&sf#6738-/?vV_" -Q "SELECT 'Connection successful' AS Result"
if %ERRORLEVEL% EQU 0 (
    echo.
    echo Basic connection test passed!
) else (
    echo.
    echo Basic connection test failed with error level %ERRORLEVEL%
)
pause