CREATE TABLE EXTERNAL_PM_SCHEDULE(
	ID INT NOT NULL,
	TEST_RESULT_ID INT,
	TAG_NUMBER NVARCHAR(255),
	SCHEDULED_PM DATE,
	LAST_TEST_RESULT_DATE DATE,
	TEST_INTERVAL_DAYS INT,
	WORKORDER_ID INT
);

INSERT INTO HI_LO_TABLE(HI_LO_ID, TARGET_TABLE) VALUES (50, 'EXTERNAL_PM_SCHEDULE');

IF OBJECT_ID('V_PM_SCHEDULE_PLAN', 'V') IS NOT NULL
    DROP VIEW V_PM_SCHEDULE_PLAN;
GO
CREATE VIEW V_PM_SCHEDULE_PLAN AS 
WITH ti AS (
    SELECT * 
    FROM (
        SELECT 
            ti.id ti_id, 
            test_group_id ti_test_group_id, 
            well_section_id ti_well_section_id, 
            deactivated, 
            interval_days, 
            setdate,
            tag_number, 
            pm_number,
            row_number() OVER (
                PARTITION BY ti.test_group_id, ti.well_section_id 
                ORDER BY ti.setdate DESC, ti.id DESC
            ) rn
        FROM test_interval ti
    )
    WHERE rn = 1
),
trti AS (
    SELECT 
        tag_number, 
        pm_number, 
        TRUNC(ISNULL(tr_setdate, ti.setdate) + interval_days - GETDATE()) days_to_next, 
        ti_test_group_id, 
        ti_id, 
        tr_id, 
        ISNULL(tr_setdate, ti.setdate) tr_setdate, 
        test_result_type_id trt_id, 
        deactivated, 
        remark, 
        interval_days, 
        ti_well_section_id well_section_id, 
        test_verification_type_id
    FROM ti
    LEFT JOIN (
        SELECT * 
        FROM (
            SELECT DISTINCT 
                tr.id tr_id, 
                test_group_id, 
                well_section_id, 
                tr.setdate tr_setdate, 
                test_result_type_id, 
                remark, 
                test_verification_type_id,
                row_number() OVER (
                    PARTITION BY tr.test_group_id, tr.well_section_id 
                    ORDER BY tr.setdate DESC, tr.id DESC
                ) rn 
            FROM (
                SELECT 
                    id, 
                    setdate, 
                    test_group_id, 
                    well_section_id, 
                    test_result_type_id, 
                    remark, 
                    test_verification_type_id 
                FROM test_result 
                WHERE (unplanned IS NULL OR unplanned = 0) 
                AND setdate >= (SELECT MIN(setdate) FROM ti)
            ) tr
        ) 
        WHERE rn = 1
    ) tr ON ti_test_group_id = tr.test_group_id 
       AND ti_well_section_id = tr.well_section_id
)
SELECT 
    trti.tag_number, 
    trti.pm_number, 
    trti.days_to_next, 
    trti.ti_test_group_id test_group_id, 
    trti.ti_id, 
    trti.tr_id, 
    trti.tr_setdate setdate,
    trt.id trt_id, 
    trt.description, 
    ws.section_type_id,
    ws.well_id, 
    trti.deactivated, 
    trti.remark, 
    test_type_id, 
    trti.interval_days, 
    test_object_id, 
    trti.well_section_id, 
    trti.test_verification_type_id,
    tob.shortcaption,
    eps.scheduled_pm ext_next_test_date, 
    eps.last_test_result_date ext_last_test_date, 
    eps.test_interval_days ext_interval_days, 
    eps.workorder_id ext_workorder_id
FROM trti
LEFT JOIN test_result_type trt ON trt.id = trt_id
LEFT JOIN well_section ws ON trti.well_section_id = ws.id
LEFT JOIN test_group tg ON tg.id = ti_test_group_id
LEFT JOIN test_object tob ON tob.id = tg.test_object_id
LEFT JOIN external_pm_schedule eps ON trti.tr_id = eps.test_result_id;
GO