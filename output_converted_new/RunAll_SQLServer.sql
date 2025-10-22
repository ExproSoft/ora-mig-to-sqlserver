USE WIMS_AT;
GO
-- SQL Server version of RunAll.sql
-- This will run all the update scripts for this release

-- Note: SQLCMD uses :r syntax to include other files instead of @@
:r d:\study\ai\ora-mig-to-sqlserver\output_converted_new\Import.sql
:r d:\study\ai\ora-mig-to-sqlserver\output_converted_new\Task-1991.sql
:r d:\study\ai\ora-mig-to-sqlserver\output_converted_new\Task-2047.sql
:r d:\study\ai\ora-mig-to-sqlserver\output_converted_new\Task-2096.sql
:r d:\study\ai\ora-mig-to-sqlserver\output_converted_new\Task-2120.sql
:r d:\study\ai\ora-mig-to-sqlserver\output_converted_new\Task-2238.sql
:r d:\study\ai\ora-mig-to-sqlserver\output_converted_new\Task-2242.sql
:r d:\study\ai\ora-mig-to-sqlserver\output_converted_new\Task-2243.sql
:r d:\study\ai\ora-mig-to-sqlserver\output_converted_new\Task-DC.sql

-- We now save that you today upgraded to version 5.x, increment ID and insert literal version string below:
-- INSERT INTO SchemaChangeLog (Id, DateApplied, WimsVersion) VALUES (xx, GETDATE(), '5.x');

GO