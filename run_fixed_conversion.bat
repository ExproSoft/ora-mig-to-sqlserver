@echo off
setlocal

echo Oracle to SQL Server Conversion - Fixed Version
echo =================================================

set SERVER=win-web-02
set DATABASE=WIMS_AT
set USERNAME=sa
set "PASSWORD=gci;0-&sf#6738-/?vV_"

echo Running fixed conversion scripts...
echo.

cd /d D:\study\ai\ora-mig-to-sqlserver
sqlcmd -S %SERVER% -d %DATABASE% -U %USERNAME% -P "%PASSWORD%" -i "output_converted_fixed/RunAllAndExit_SQLServer.sql"

if %ERRORLEVEL% EQU 0 (
    echo.
    echo Conversion completed successfully!
) else (
    echo.
    echo Conversion failed with error level %ERRORLEVEL%
    echo Please check the error messages above
)

pause