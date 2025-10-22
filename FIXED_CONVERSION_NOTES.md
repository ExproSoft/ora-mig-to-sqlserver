# Fixed Conversion Issues

## Issues Fixed

### 1. Password Special Characters in Batch File
**Problem**: The password contained special characters that were causing issues in the batch file execution.
**Solution**: Properly escaped the password in the batch file using quotes.

### 2. Duplicate Object Creation - IMPORT_CATEGORY_TYPE
**Problem**: The `IMPORT_CATEGORY_TYPE` table was being created multiple times.
**Solution**: Added `IF OBJECT_ID()` check to drop the table if it exists before creating it in Import.sql.

### 3. Datetime2 vs Int Type Mismatch - V_TEST_RESULT_INTERVALS
**Problem**: Operand type clash between datetime2 and int in the view.
**Solution**: Used `DATEADD(day, ti.INTERVAL_DAYS, tr.SETDATE)` to properly convert the datetime.

### 4. Duplicate Column Names - BARRIER_ORDER
**Problem**: The `ISACTIVE` column was being added to the `BARRIER_ORDER` table when it already existed.
**Solution**: Added check `IF NOT EXISTS` to only add the column if it doesn't already exist.

### 5. Foreign Key Constraint Issues - BLEED_OFF_TOP_UP_RESULT_TYPE
**Problem**: Foreign key constraints were not being properly dropped before dropping the referenced table.
**Solution**: Used dynamic SQL to find and drop all foreign key constraints referencing the table before dropping the table itself.

### 6. Constraint Creation Order
**Problem**: Foreign key constraints were being created before the referenced table existed.
**Solution**: Reordered operations to create the table first, then add the foreign key constraints.

### 7. Duplicate Column Names - annulus_bleed_off and annulus_top_up
**Problem**: The `bleed_off_top_up_result_type_id` column was being added to these tables when it might already exist.
**Solution**: Added check `IF NOT EXISTS` to only add the column if it doesn't already exist.

### 8. Missing Files in RunAll_SQLServer.sql
**Problem**: The RunAll_SQLServer.sql file referenced files that didn't exist in the output_converted_fixed directory.
**Solution**: Removed references to non-existent files from RunAll_SQLServer.sql.

### 9. Oracle TRUNC Function Compatibility
**Problem**: "TRUNC is not a recognized built-in function name" error when executing views.
**Solution**: Replaced Oracle's `TRUNC()` function with SQL Server equivalent `CAST(FLOOR(CAST(expression AS FLOAT)) AS INT)`.

### 10. Extended Property Duplication Errors
**Problem**: "Property cannot be added. Property 'MS_Description' already exists" errors when adding extended properties.
**Solution**: Added checks using `IF NOT EXISTS (SELECT * FROM sys.extended_properties ...)` before adding extended properties.

### 11. Foreign Key Reference Errors
**Problem**: "Foreign key 'FK__LOG__WELL_ID__68A8708A' references invalid table 'WELL'" errors.
**Solution**: Separated foreign key constraint creation from table creation and added checks to ensure referenced tables exist.

### 12. ORDER BY Clause in Views
**Problem**: "The ORDER BY clause is invalid in views, inline functions, derived tables, subqueries, and common table expressions" errors.
**Solution**: Added `TOP 100 PERCENT` to views that contain ORDER BY clauses.

### 13. CTE Syntax Issues
**Problem**: "Incorrect syntax near the keyword 'with'" errors in common table expressions.
**Solution**: Ensured proper semicolon termination before WITH statements.

### 14. Quoted Identifier Issues
**Problem**: "Incorrect syntax near 'V_TEST_RESULT_OVERVIEW_DC'" errors due to quoted identifiers.
**Solution**: Removed quoted identifiers from view names in CREATE VIEW statements.

### 15. Oracle Outer Join Syntax
**Problem**: Oracle-specific outer join syntax (+) caused syntax errors.
**Solution**: Converted Oracle outer join syntax to standard SQL JOIN syntax.

## Files Modified

1. `output_converted_fixed\Import.sql` - Fixed duplicate table creation
2. `output_converted_fixed\Task-1909.sql` - Fixed datetime type conversion
3. `output_converted_fixed\WMO-1902.sql` - Fixed duplicate column issue
4. `output_converted_fixed\task-1860.sql` - Fixed multiple issues with table creation, columns, constraints, and data insertion
5. `output_converted_fixed\RunAll_SQLServer.sql` - Removed references to non-existent files
6. `run_fixed_conversion.bat` - Fixed password escaping
7. `output_converted_new\Import.sql` - Fixed duplicate object creation and extended property issues
8. `output_converted_new\Task-1991.sql` - Fixed TRUNC function compatibility and duplicate object issues
9. `output_converted_new\Task-2047.sql` - Fixed extended property duplication, foreign key reference errors, and duplicate object issues
10. `output_converted_new\Task-2096.sql` - Fixed ORDER BY clause issues in views
11. `output_converted_new\Task-DC.sql` - Fixed CTE syntax issues and quoted identifier issues

## Testing

To test the fixes, run the following command:

```bash
sqlcmd -S win-web-02 -d WIMS_AT -U sa -P "gci;0-&sf#6738-/?vV_" -i "output_converted_fixed/RunAllAndExit_SQLServer.sql"
```

Or use the provided batch file:
```bash
run_fixed_conversion.bat
```

## Additional Notes

- All fixes include proper checks to prevent errors if the script is run multiple times
- Constraints are dropped before being recreated to prevent duplication errors
- Data is only inserted if tables are empty to prevent primary key violations
- Column existence checks prevent "Column already exists" errors
- Proper ordering of operations ensures foreign key constraints are created after referenced tables exist
- Extended property checks prevent duplication errors
- Oracle-specific functions are replaced with SQL Server equivalents
- Views with ORDER BY clauses use TOP 100 PERCENT to maintain sorting while being compatible with SQL Server