USE WIMS_AT;
GO
-- SQL Server version of RunAll.sql
-- This will run all the update scripts for this release

-- Note: SQLCMD uses :r syntax to include other files instead of @@

-- Execute Import first as it creates base tables
:r d:\study\ai\ora-mig-to-sqlserver\output_converted_new\Import.sql

-- Execute task-1860.sql next as it creates the BLEED_OFF_TOP_UP_RESULT_TYPE table
:r d:\study\ai\ora-mig-to-sqlserver\output_converted_new\task-1860.sql

-- Execute other scripts in order
:r d:\study\ai\ora-mig-to-sqlserver\output_converted_new\Task-1909.sql
:r d:\study\ai\ora-mig-to-sqlserver\output_converted_new\WMO-1902.sql

-- Add other files as needed

-- We now save that you today upgraded to version 5.x, increment ID and insert literal version string below:
-- INSERT INTO SchemaChangeLog (Id, DateApplied, Version) VALUES (xx, GETDATE(), '5.x');

GO