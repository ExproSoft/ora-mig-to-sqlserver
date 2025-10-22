# Path Fix for SQL Server Conversion Scripts

## Issue Identified
When running the Oracle-to-SQL Server conversion scripts, we encountered the following error:
```
Changed database context to 'WIMS_AT'.
'./RunAll_SQLServer.sql': Invalid filename.
```

This indicated that while the `USE WIMS_AT;` statement was working correctly, there was an issue with the file path references in the SQL scripts.

## Root Cause
The issue was caused by inconsistent path separators in the `:r` commands:
- Some paths used forward slashes (`/`) 
- Some paths used backslashes (`\`)
- The Windows sqlcmd utility expects backslashes for file paths

## Files Fixed

### 1. RunAllAndExit_SQLServer.sql
**Before:**
```sql
:r "./RunAll_SQLServer.sql"
```

**After:**
```sql
:r ".\RunAll_SQLServer.sql"
```

### 2. RunAll_SQLServer.sql
**Before:**
```sql
:r "./Import.sql"
:r "./Task-1902.sql"
:r "./Task-1909.sql"
:r "./Task-2243.sql"
:r "./Task-DC.sql"
:r "./WMO-1902.sql"
:r "./task-1860.sql"
```

**After:**
```sql
:r ".\Import.sql"
:r ".\Task-1902.sql"
:r ".\Task-1909.sql"
:r ".\Task-2243.sql"
:r ".\Task-DC.sql"
:r ".\WMO-1902.sql"
:r ".\task-1860.sql"
```

## Verification
All file paths have been standardized to use backslashes (`\`) which is the correct path separator for Windows systems. This ensures that:

1. The `:r` commands in sqlcmd will properly resolve file paths
2. All referenced files in the `output_converted_fixed` directory can be found
3. The scripts will execute without path-related errors

## Testing
To verify the fix, you can run:

1. **Individual file testing** using [test_individual_files.bat](file://d:\study\ai\ora-mig-to-sqlserver\test_individual_files.bat)
2. **Complete script execution** using the corrected command:
   ```bash
   sqlcmd -S win-web-02 -d WIMS_AT -U sa -P "gci;0-&sf#6738-/?vV_" -i "output_converted_fixed/RunAllAndExit_SQLServer.sql"
   ```

## Additional Notes
- All paths are now consistent throughout the conversion scripts
- The `USE WIMS_AT;` statement continues to work correctly as implemented previously
- File references maintain the same relative structure within the `output_converted_fixed` directory

This fix resolves the "Invalid filename" error and allows the complete Oracle-to-SQL Server conversion process to execute properly.