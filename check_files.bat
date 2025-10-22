@echo off
cd /d D:\study\ai\ora-mig-to-sqlserver\output_converted_fixed
echo Current directory:
cd
echo.
echo Files in current directory:
dir
echo.
echo Testing if RunAll_SQLServer.sql exists:
if exist RunAll_SQLServer.sql (
    echo RunAll_SQLServer.sql found
) else (
    echo RunAll_SQLServer.sql NOT found
)
echo.
echo Testing if Import.sql exists:
if exist Import.sql (
    echo Import.sql found
) else (
    echo Import.sql NOT found
)
pause