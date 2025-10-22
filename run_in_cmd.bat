@echo off
cd /d D:\study\ai\ora-mig-to-sqlserver
echo Running in Windows Command Prompt...
cmd /c "sqlcmd -S win-web-02 -d WIMS_AT -U sa -P \"gci;0-&sf#6738-/?vV_\" -i \"output_converted_fixed/RunAllAndExit_SQLServer.sql\""
if %ERRORLEVEL% EQU 0 (
    echo.
    echo Script executed successfully!
) else (
    echo.
    echo Script failed with error level %ERRORLEVEL%
)
pause