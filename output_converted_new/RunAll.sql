set verify on;

-- This will run all the update scripts for this release
-- HOW TO RUN THIS:
-- set SQLPATH (environment variable) to the directory where this file exists first, e.g., "C:\somewhere\upgrades\", directory first,
-- then just execute normally by @"<full path>\RunAll.sql" when started from command line OR @@"RunAll.sql" from inside SQL*Plus

--@"../SafeUpgrade.sql";


--@@".\WMO-XXX.sql";
@@".\Import.sql";
@@".\Task-1991.sql";
@@".\Task-2047.sql";
@@".\Task-2096.sql";
@@".\Task-2120.sql";
@@".\Task-2238.sql";
@@".\Task-2242.sql";
@@".\Task-2243.sql";
@@".\Task-DC.sql";



-- We now save that you today upgraded to version 5.x, increment ID and insert literal version string below:
-- INSERT INTO SchemaChangeLog (Id, DateApplied, WimsVersion) VALUES (xx, GETDATE() , '5.x');
