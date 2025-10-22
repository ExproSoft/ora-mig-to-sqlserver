@echo off
cd /d D:\study\ai\ora-mig-to-sqlserver
echo Testing direct SQL Server query...
sqlcmd -S win-web-02 -d WIMS_AT -U sa -P "gci;0-&sf#6738-/?vV_" -Q "SELECT @@VERSION"
if %ERRORLEVEL% EQU 0 (
    echo.
    echo Direct query executed successfully!
) else (
    echo.
    echo Direct query failed with error level %ERRORLEVEL%
)
pause