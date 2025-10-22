IF OBJECT_ID('V_TEST_RESULT_OVERVIEW_DC', 'V') IS NOT NULL
    DROP VIEW V_TEST_RESULT_OVERVIEW_DC;
GO
CREATE VIEW "V_TEST_RESULT_OVERVIEW_DC" ("TEST_RESULT_ID", "SETDATE", "REMARK", "TEST_GROUP_ID", "WELL_ID", "WELL_SECTION_ID", "TEST_RESULT_TYPE_ID", "TEST_TYPE_ID", "TEST_OBJECT_ID", "VERIFICATION_TYPE", "LOCATION_TYPE_ID", "FIRST_TR_TYPE_BY_SEV", "TEST_RESULT_TYPE_DESCR", "TEST_VERIFICATION_TYPE_ID", "TEST_INTERVAL_ID", "INTERVAL_DAYS", "DEACTIVATED", "LAST_TEST_INTERVAL_ID") AS 
  WITH tf AS
  (SELECT result.id TEST_RESULT_ID,
	result.TEST_VERIFICATION_TYPE_ID,
	ws.Id as WELL_SECTION_ID,
	ws.well_id,
	ws.section_type_id,
	result.test_group_id,
	result.setdate,
	o.shortcaption as TEST_OBJECT_SHORTCAPTION,
	o.Id As Test_OBJECT_ID,
	o.test_object_type_id,
	result.test_result_type_id, t.ID test_type_id,
	level_one.id LEVEL_ONE_ID, level_two.id LEVEL_TWO_ID, test_result_type.description TEST_RESULT_TYPE,
	result.remark, result.TEST_VERIFICATION_TYPE_ID VERIFICATION_TYPE,
    tvt.description VERIFICATION_DESC,
	treastype.description test_reason_description,
	CASE WHEN section_count.NO_OF_SECTIONS = 2 THEN CASE WHEN st.ID = 1 THEN 'Tubing' ELSE st.Description END ELSE st.DESCRIPTION END SECTION
FROM test_result result,
	test_group g,
	test_object o,
	test_type t,
	well_section ws,
	section_type st,
	well,
	wellslot,
    test_accept_criteria ac,
    (SELECT MAX(re.id) AS Test_Result_Id
          FROM test_result re
      GROUP BY re.well_section_id, re.test_accept_criteria_id) lim,
	level_one, level_two, test_result_type, test_reason_type treastype, test_verification_type tvt,
	( SELECT well_id, count(*) NO_OF_SECTIONS FROM WELL_SECTION GROUP BY WELL_ID) section_count
WHERE result.test_group_id = g.id
    AND g.test_object_id = o.id
    AND ws.id = result.well_section_id
    AND ws.section_type_id = st.id
    AND ws.well_id = section_count.well_id
    AND g.TEST_TYPE_ID = t.ID
    AND well.id = ws.well_id
    AND wellslot.id = well.wellslot_id
    AND wellslot.level_one_id = level_one.id
    AND level_one.level_two_id = level_two.id
    AND TEST_RESULT_TYPE.id = result.TEST_RESULT_TYPE_ID
    AND result.test_verification_type_id = tvt.id
    AND treastype.id  IS NULL OR  tvt.id
    AND treastype.id  = result.TEST_REASON_TYPE_ID
    AND result.test_accept_criteria_id = ac.id
    AND lim.test_result_id = result.id
    ),
vtrf_source as
(select distinct tr.test_result_id, tr.setdate, tr.remark,
tr.test_group_id,
tr.well_id, tr.well_section_id, tr.test_result_type_id, tr.test_type_id, tr.test_object_id, verification_type, location_type_id,
FIRST_VALUE(trt.id) OVER
    (PARTITION BY tr.test_type_id, tr.well_section_id, tr.test_group_id, tob.LOCATION_TYPE_ID ORDER BY tr.SETDATE DESC, trt.SEVERITY ASC) first_tr_type_by_sev,
trt.description as test_result_type_descr, tr.TEST_VERIFICATION_TYPE_ID
from tf tr
left join test_result_type trt on trt.id = tr.test_result_type_id
left join test_object tob on tob.id = tr.test_object_id
where not test_result_id is null),
vtr_full as
(select distinct ctn.*,
  ti.ID TEST_INTERVAL_ID,
ti.interval_days,
ti.deactivated
from vtrf_source ctn
left join test_interval ti on ti.test_group_id = ctn.test_group_id and ti.well_section_id = ctn.well_section_id and ti.setdate <= ctn.setdate),
ticte as (
	select distinct first_value(ti.id) over (partition by ti.test_group_id, ti.well_section_id order by ti.setdate desc) last_test_interval_id
  from test_interval ti where test_group_id in (select distinct test_group_id from test_accept_criteria)
)
select "TEST_RESULT_ID","SETDATE","REMARK","TEST_GROUP_ID","WELL_ID","WELL_SECTION_ID","TEST_RESULT_TYPE_ID","TEST_TYPE_ID","TEST_OBJECT_ID","VERIFICATION_TYPE","LOCATION_TYPE_ID","FIRST_TR_TYPE_BY_SEV","TEST_RESULT_TYPE_DESCR","TEST_VERIFICATION_TYPE_ID","TEST_INTERVAL_ID","INTERVAL_DAYS","DEACTIVATED","LAST_TEST_INTERVAL_ID" from v_test_result_full tr
left join ticte on tr.TEST_INTERVAL_ID = ticte.last_test_interval_id
;
GO