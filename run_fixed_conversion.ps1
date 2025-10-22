Write-Host "Running fixed SQL Server conversion..." -ForegroundColor Green
sqlcmd -S win-web-02 -d WIMS_AT -U sa -P "gci;0-&sf#6738-/?vV_" -i "output_converted_fixed/RunAllAndExit_SQLServer.sql"
Write-Host "Conversion completed." -ForegroundColor Green