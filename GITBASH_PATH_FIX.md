# Git Bash Path Fix for SQL Server Conversion Scripts

## Issue Identified
When running the Oracle-to-SQL Server conversion scripts in Git Bash/MINGW64, we encountered the following error:
```
Changed database context to 'WIMS_AT'.
'.\RunAll_SQLServer.sql': Invalid filename.
```

This occurred despite our previous fix because Git Bash has specific requirements for path handling in sqlcmd.

## Root Cause
Based on memory knowledge:
1. "When using sqlcmd in Git Bash/MINGW64 on Windows, use forward slashes (/) in file paths instead of backslashes (\) to ensure compatibility"
2. "When using sqlcmd INCLUDE statements in Git Bash/MINGW64, avoid './' prefix in relative file paths as it can cause 'Invalid filename' errors"

## Solution Applied
Removed the './' prefix and standardized all paths to use forward slashes without the leading dot-slash.

## Files Fixed

### 1. RunAllAndExit_SQLServer.sql
**Before:**
```sql
:r ".\RunAll_SQLServer.sql"
```

**After:**
```sql
:r "RunAll_SQLServer.sql"
```

### 2. RunAll_SQLServer.sql
**Before:**
```sql
:r ".\Import.sql"
:r ".\Task-1902.sql"
:r ".\Task-1909.sql"
:r ".\Task-2243.sql"
:r ".\Task-DC.sql"
:r ".\WMO-1902.sql"
:r ".\task-1860.sql"
```

**After:**
```sql
:r "Import.sql"
:r "Task-1902.sql"
:r "Task-1909.sql"
:r "Task-2243.sql"
:r "Task-DC.sql"
:r "WMO-1902.sql"
:r "task-1860.sql"
```

## Verification
- All paths now use forward slashes as required by Git Bash
- All paths avoid the './' prefix that causes issues in Git Bash
- File references maintain the same relative structure within the `output_converted_fixed` directory

## Testing
You can now run the complete conversion using:
```bash
sqlcmd -S win-web-02 -d WIMS_AT -U sa -P "gci;0-&sf#6738-/?vV_" -i "output_converted_fixed/RunAllAndExit_SQLServer.sql"
```

This fix specifically addresses the compatibility issues between sqlcmd and Git Bash/MINGW64 environments, ensuring the Oracle-to-SQL Server conversion process executes properly in this specific shell environment.