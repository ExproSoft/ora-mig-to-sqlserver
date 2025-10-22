USE WIMS_AT;
GO

-- Drop foreign key constraints first before dropping the table
-- Use dynamic SQL to drop constraints by pattern matching
DECLARE @sql NVARCHAR(MAX) = '';

SELECT @sql = @sql + 'ALTER TABLE ' + SCHEMA_NAME(fk.schema_id) + '.' + OBJECT_NAME(fk.parent_object_id) + ' DROP CONSTRAINT ' + fk.name + ';'
FROM sys.foreign_keys fk
JOIN sys.tables t ON fk.referenced_object_id = t.object_id
WHERE t.name = 'BLEED_OFF_TOP_UP_RESULT_TYPE';

IF LEN(@sql) > 0
    EXEC sp_executesql @sql;
GO

-- Now drop the table
IF OBJECT_ID('WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE', 'U') IS NOT NULL 
    DROP TABLE WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE;
GO

-- Create the table first
CREATE TABLE WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE(
    ID INT, 
    DESCRIPTION NVARCHAR(255), 
    IS_BLEEDOFF INT,
    PRIMARY KEY(ID)
);
GO

-- Check if columns exist before adding them to prevent duplicates
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('WIMS_AT.annulus_bleed_off') AND name = 'bleed_off_top_up_result_type_id')
BEGIN
    ALTER TABLE WIMS_AT.annulus_bleed_off ADD bleed_off_top_up_result_type_id INT;
END
GO

-- Check if columns exist before adding them to prevent duplicates
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('WIMS_AT.annulus_top_up') AND name = 'bleed_off_top_up_result_type_id')
BEGIN
    ALTER TABLE WIMS_AT.annulus_top_up ADD bleed_off_top_up_result_type_id INT;
END
GO

-- Now create the foreign key constraints after the table exists
-- Drop constraint if it exists before adding it
IF EXISTS (SELECT * FROM sys.foreign_keys WHERE name = 'fk_bo_to_result_type')
    ALTER TABLE WIMS_AT.annulus_bleed_off DROP CONSTRAINT fk_bo_to_result_type;
GO

ALTER TABLE WIMS_AT.annulus_bleed_off ADD CONSTRAINT fk_bo_to_result_type FOREIGN KEY (bleed_off_top_up_result_type_id) REFERENCES WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE(ID);
GO

-- Drop constraint if it exists before adding it
IF EXISTS (SELECT * FROM sys.foreign_keys WHERE name = 'fk_bleed_top_result_type')
    ALTER TABLE WIMS_AT.annulus_top_up DROP CONSTRAINT fk_bleed_top_result_type;
GO

ALTER TABLE WIMS_AT.annulus_top_up ADD CONSTRAINT fk_bleed_top_result_type FOREIGN KEY (bleed_off_top_up_result_type_id) REFERENCES WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE(ID);
GO

-- Insert data only if table is empty to prevent duplicates
IF NOT EXISTS (SELECT 1 FROM WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE)
BEGIN
    INSERT INTO WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE VALUES (1, 'Bleeds off', 1);
    INSERT INTO WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE VALUES (2, 'Bleeds off but builds back up', 1);
    INSERT INTO WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE VALUES (3, 'Dead', 1);
    INSERT INTO WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE VALUES (4, 'No bleed-off attempted', 1);
    INSERT INTO WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE VALUES (5, 'Unable to bleed off', 1);
    INSERT INTO WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE VALUES (6, 'Fluid at surface', 0);
    INSERT INTO WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE VALUES (7, 'Top-up commenced', 0);
    INSERT INTO WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE VALUES (8, 'Top-up only', 0);
    INSERT INTO WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE VALUES (9, 'Topped up', 0);
    INSERT INTO WIMS_AT.BLEED_OFF_TOP_UP_RESULT_TYPE VALUES (10, 'Unable to top up', 0);
END
GO