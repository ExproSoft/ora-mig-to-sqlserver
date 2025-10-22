ALTER TABLE LEVEL_ONE ADD(
    ANNUAL_CORROSION_RATE INT,
    MAOP INT
);
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Maximum Allowed Operating Pressure', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'LEVEL_ONE', @level2type = N'COLUMN', @level2name = N'MAOP';
GO

ALTER TABLE CASING ADD(
    WT_ORIG INT,
    SMYS INT
);
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Original Wall Thickness', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'CASING', @level2type = N'COLUMN', @level2name = N'WT_ORIG';
GO
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Specified Minimum Yield Strength', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'CASING', @level2type = N'COLUMN', @level2name = N'SMYS';
GO

INSERT INTO WELLHEAD_TYPE VALUES(4, 'API Wellhead');
INSERT INTO WELLHEAD_TYPE VALUES(5, 'Field Fabricated');
INSERT INTO WELLHEAD_TYPE VALUES(6, 'Threaded Production');

ALTER TABLE CORROSION ADD(
    AXIAL_LENGTH INT
);
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Axial length of corrosion anomaly at given depth', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'CORROSION', @level2type = N'COLUMN', @level2name = N'AXIAL_LENGTH';
GO

------- NOT DONE -------------
CREATE TABLE CENSUS_DATA(
    ID INT PRIMARY KEY,
    SETDATE DATE,
    WELL_ID INT NOT NULL,
    CENSUS_1_SQD INT,
    CENSUS_2_SQD INT,
    CENSUS_3_SQD INT,
    CENSUS_4_SQD INT,
    CENSUS_5_SQD INT,
    CENSUS_6_SQD INT,
    CENSUS_7_SQD INT,
    CENSUS_8_SQD INT,
    CENSUS_9_SQD INT,
    CENSUS_POP_PR_ACRE INT
    --AS ?????? SOMETHING LIKE IF EXPRESSED IN MILES --> ((CENSUS_1_SQD + CENSUS_2_SQD + CENSUS_3_SQD + CENSUS_4_SQD + CENSUS_5_SQD + CENSUS_6_SQD + CENSUS_7_SQD + CENSUS_8_SQD + CENSUS_9_SQD) / NULLIF((3.1415926 * POWER(9,2)) * 640),0) VIRTUAL
);
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Census population within 1 square mile of the well', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'CENSUS_DATA', @level2type = N'COLUMN', @level2name = N'CENSUS_1_SQD';
GO
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Census population within 2 square miles of the well', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'CENSUS_DATA', @level2type = N'COLUMN', @level2name = N'CENSUS_2_SQD';
GO
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Census population within 3 square miles of the well', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'CENSUS_DATA', @level2type = N'COLUMN', @level2name = N'CENSUS_3_SQD';
GO
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Census population within 4 square miles of the well', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'CENSUS_DATA', @level2type = N'COLUMN', @level2name = N'CENSUS_4_SQD';
GO
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Census population within 5 square miles of the well', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'CENSUS_DATA', @level2type = N'COLUMN', @level2name = N'CENSUS_5_SQD';
GO
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Census population within 6 square miles of the well', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'CENSUS_DATA', @level2type = N'COLUMN', @level2name = N'CENSUS_6_SQD';
GO
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Census population within 7 square miles of the well', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'CENSUS_DATA', @level2type = N'COLUMN', @level2name = N'CENSUS_7_SQD';
GO
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Census population within 8 square miles of the well', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'CENSUS_DATA', @level2type = N'COLUMN', @level2name = N'CENSUS_8_SQD';
GO
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Census population within 9 square miles of the well', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'CENSUS_DATA', @level2type = N'COLUMN', @level2name = N'CENSUS_9_SQD';
GO
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Census population density calculated per acre around the well', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'CENSUS_DATA', @level2type = N'COLUMN', @level2name = N'CENSUS_POP_PR_ACRE';
GO

CREATE TABLE NEARBY_STRUCTURES(
    ID INT PRIMARY KEY,
    SETDATE DATE,
    WELL_ID INT NOT NULL,
    DISTANCE INT,
    POPULATION INT
);
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Distance of structure from well', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'NEARBY_STRUCTURES', @level2type = N'COLUMN', @level2name = N'DISTANCE';
GO
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'Population inside the structure', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'NEARBY_STRUCTURES', @level2type = N'COLUMN', @level2name = N'POPULATION';
GO

CREATE TABLE LOG (
    ID INT PRIMARY KEY,
    SETDATE DATE,
    LOG_CATEGORY NVARCHAR(255),
    OPERATOR NVARCHAR(255),
    PRESSURE_WH DECIMAL(10,2),
    PRESSURE_ANNULUS DECIMAL(10,2),
    DATUM NVARCHAR(255),
    ELEVATION DECIMAL(10,2),
    ELEVATION_CORRECTION DECIMAL(10,2),
    ANALYSIS_COMPLETED INT,
    DEPTH_TOTAL_LOGGED DECIMAL(10,2),
    DEPTH_TOP_LOGGED_INTERVAL DECIMAL(10,2),
    DEPTH_BTM_LOGGED_INTERVAL DECIMAL(10,2),
    PERFORATIONS_COVERED NVARCHAR(255),
    TOOLS_COVERED_WITH_MATERIALS NVARCHAR(255),
    NO_OF_COPIES_RECEIVED INT,
    NO_OF_COPIES_ARCHIVED INT,
    JOB_COMMENTS NVARCHAR(2000),
    ATTACHMENT NVARCHAR(255),
    WELL_ID INT,
    ACTIVITY_ID INT,
    CASING_ID INT,
    FOREIGN KEY (WELL_ID) REFERENCES WELL(ID),
    FOREIGN KEY (ACTIVITY_ID) REFERENCES ACTIVITY(ID),
    FOREIGN KEY (CASING_ID) REFERENCES CASING(ID) 
);

CREATE TABLE LOG_ANALYSIS (
    ID INT PRIMARY KEY,
    LOG_ID INT,
    DATE_ANALYZED DATE,
    ANALYZED_BY NVARCHAR(255),
    COULD_NOT_TAG_BOTTOM INT,
    DEPTH_OF_REF_LOG DECIMAL(10,2),
    WELLBORE_FLUID_LEVEL DECIMAL(10,2),
    CEMENT_TOP DECIMAL(10,2),
    CEMENT_BTM DECIMAL(10,2),
    PRODUCING_ZONE_TOP DECIMAL(10,2),
    PRODUCING_ZONE_BTM DECIMAL(10,2),
    PAY_INTERVAL DECIMAL(10,2),
    POROSITY_AVERAGE DECIMAL(10,2),
    WATER_SATURATION_AVERAGE DECIMAL(10,2),
    COMMENTS NVARCHAR(2000),
    FOREIGN KEY (ANALYZED_BY) REFERENCES USERS(USERID),
    FOREIGN KEY (LOG_ID) REFERENCES LOG(ID)	
);

CREATE TABLE LOG_DATA_GENERAL (
    ID INT PRIMARY KEY,
    LOG_ID INT,
    DEPTH_TOP DECIMAL(10,2),
    DEPTH_BTM DECIMAL(10,2),
    FIXED INT,
    COMMENTS NVARCHAR(2000),
    FOREIGN KEY (LOG_ID) REFERENCES LOG(ID)	
);

CREATE TABLE LOG_DATA_NEUTRON (
    ID INT PRIMARY KEY,
    LOG_ID INT,
    DEPTH_TOP DECIMAL(10,2),
    DEPTH_BTM DECIMAL(10,2),
    FIXED INT,
    COMMENTS NVARCHAR(2000),
    PROBLEM_TYPE NVARCHAR(255),
    FOREIGN KEY (LOG_ID) REFERENCES LOG(ID)	
);

CREATE TABLE LOG_DATA_CEMENT_BOUND (
    ID INT PRIMARY KEY,
    LOG_ID INT,
    DEPTH_TOP DECIMAL(10,2),
    DEPTH_BTM DECIMAL(10,2),
    FIXED INT,
    COMMENTS NVARCHAR(2000),
    BOND_CONDITION NVARCHAR(255),
    FOREIGN KEY (LOG_ID) REFERENCES LOG(ID)	
);

CREATE TABLE LOG_DATA_FLUX_LEAKAGE (
    ID INT PRIMARY KEY,
    LOG_ID INT,
    JOINT INT,
    DEPTH DECIMAL(10,2),
    METAL_LOSS DECIMAL(10,2),
    LOCATION NVARCHAR(255),
    TYPE NVARCHAR(255),
    FIXED INT,
    LENGTH DECIMAL(10,2),
    WIDTH DECIMAL(10,2),
    ANOMALY_CLASS NVARCHAR(255),
    ANOMALY_DESCRIPTION NVARCHAR(255),
    PRES_BURST_OPERATOR DECIMAL(10,2),
    PRES_BURST_SERVICE_COMPANY DECIMAL(10,2),
    COMMENTS NVARCHAR(2000),
    FOREIGN KEY (LOG_ID) REFERENCES LOG(ID)	
);

CREATE TABLE RISK_MODEL (
    ID INT PRIMARY KEY,
    NAME VARCHAR(255) NOT NULL,
    VERSION INT,
    DESCRIPTION VARCHAR(1000),
    SERVICE VARCHAR(255)
);

CREATE TABLE RISK_MODEL_PARAM (
    ID INT PRIMARY KEY,
    RISK_MODEL_ID INT NOT NULL,
    NAME VARCHAR(255) NOT NULL,
    DESCRIPTION VARCHAR(1000),
    UNITS VARCHAR(255),
    HIGH_FREQUENCY INT,
    HAS_COMMENTS INT,
    FOREIGN KEY (RISK_MODEL_ID) REFERENCES RISK_MODEL(ID)
);
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'True if this parameter will be calculated on a daily basis, false otherwise', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'RISK_MODEL_PARAM', @level2type = N'COLUMN', @level2name = N'HIGH_FREQUENCY';
GO
EXEC sp_addextendedproperty @name = N'MS_Description', @value = N'True if this parameter has section notes for the well, false otherwise', @level0type = N'SCHEMA', @level0name = 'dbo', @level1type = N'TABLE', @level1name = N'RISK_MODEL_PARAM', @level2type = N'COLUMN', @level2name = N'HAS_COMMENTS';
GO


CREATE TABLE RISK_MODEL_PARAM_VALUE_WELL (
    ID INT PRIMARY KEY, 
    PARAMETER_ID INT NOT NULL,
    SETDATE DATE NOT NULL,
    VALUE DECIMAL(10,2),
    WELL_ID INT,
    FOREIGN KEY (PARAMETER_ID) REFERENCES RISK_MODEL_PARAM(ID),
    FOREIGN KEY (WELL_ID) REFERENCES WELL(ID)
);
 
CREATE TABLE RISK_MODEL_PARAM_VALUE_FIELD (
    ID INT PRIMARY KEY, 
    PARAMETER_ID INT NOT NULL,
    SETDATE DATE NOT NULL,
    VALUE DECIMAL(10,2),
    LEVEL_ONE_ID INT,
    FOREIGN KEY (PARAMETER_ID) REFERENCES RISK_MODEL_PARAM(ID),
    FOREIGN KEY (LEVEL_ONE_ID) REFERENCES LEVEL_ONE(ID)
);

CREATE TABLE RISK_MODEL_PARAM_VALUE_CALC (
    ID INT PRIMARY KEY, 
    PARAMETER_ID INT NOT NULL,
    SETDATE DATE NOT NULL,
    VALUE DECIMAL(10,2),
    WELL_ID INT,
    FOREIGN KEY (PARAMETER_ID) REFERENCES RISK_MODEL_PARAM(ID),
    FOREIGN KEY (WELL_ID) REFERENCES WELL(ID)
);

CREATE TABLE RISK_MODEL_PARAM_COMMENTS (
    ID INT PRIMARY KEY, 
    PARAMETER_ID INT NOT NULL,
    SETDATE DATE NOT NULL,
    COMMENTS VARCHAR(2000),
    WELL_ID INT,
    FOREIGN KEY (PARAMETER_ID) REFERENCES RISK_MODEL_PARAM(ID),
    FOREIGN KEY (WELL_ID) REFERENCES WELL(ID)
);

INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'RISK_MODEL');
INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'RISK_MODEL_PARAM');
INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'RISK_MODEL_PARAM_VALUE_WELL');
INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'RISK_MODEL_PARAM_VALUE_FIELD');
INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'RISK_MODEL_PARAM_VALUE_CALC');
INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'RISK_MODEL_PARAM_COMMENTS');
INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'NEARBY_STRUCTURES');
INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'CENSUS_DATA');
INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'LOG');
INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'LOG_ANALYSIS');
INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'LOG_DATA_GENERAL');
INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'LOG_DATA_NEUTRON');
INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'LOG_DATA_CEMENT_BOND');
INSERT INTO HI_LO_TABLE(HI_LO_ID,TARGET_TABLE) VALUES (10,'LOG_DATA_FLUX_LEAKAGE');
