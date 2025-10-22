# Run SQL Server conversion with environment variable for password
$env:SQL_PASSWORD = "gci;0-&sf#6738-/?vV_"

# Change to the project directory
Set-Location "D:\study\ai\ora-mig-to-sqlserver"

# Run the conversion script
sqlcmd -S win-web-02 -d WIMS_AT -U sa -P $env:SQL_PASSWORD -i "output_converted_fixed/RunAllAndExit_SQLServer.sql"

# Clean up environment variable
$env:SQL_PASSWORD = $null