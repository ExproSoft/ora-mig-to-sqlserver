@echo off
cd /d D:\study\ai\ora-mig-to-sqlserver
echo Current directory:
cd
echo.
echo Running from directory: %CD%
echo.
echo Contents of output_converted_fixed directory:
dir output_converted_fixed
echo.
echo Trying to run the script...
sqlcmd -S win-web-02 -d WIMS_AT -U sa -P "gci;0-&sf#6738-/?vV_" -i "output_converted_fixed/RunAllAndExit_SQLServer.sql"
echo.
echo Script execution completed with error level: %ERRORLEVEL%
pause