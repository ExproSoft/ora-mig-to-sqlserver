
IF OBJECT_ID('VIEW_WELL_DATA', 'V') IS NOT NULL
    DROP VIEW VIEW_WELL_DATA;
GO
CREATE VIEW VIEW_WELL_DATA as
select w2.field as asset, w2.jacket as field, a.well, i2.description as integrity_status, a.integrity_summary, ISNULL(wt.description, ' ') as well_type, ISNULL(ft.description, ' ') as flow_type, ISNULL(lca.description, ' ') as life_cycle_status,a.remark as life_cycle_remark, a.last_completion_date, a.integrity_remarks,a.dispensation_notes,a.hazards,a.visit_frequency,a.primary_barrier_status,a.secondary_barrier_status,a.tertiary_barrier_status,a.well_id from (
select w.name well,w.id well_id, wi.welltype, wi.flowtype, lc.remark, lc.life_cycle_alias_id, c1.setdate last_completion_date, i.setdate integrity_date, i.integrity_status, i.summary integrity_summary, i.id as integrity_status_id, i.remark integrity_remarks, d.remark as dispensation_notes, d2.heading as hazards, rf.annulus_a as visit_frequency, ISNULL(f1.seq, 0) as primary_barrier_status, ISNULL(f2.seq, 0) as secondary_barrier_status, ISNULL(f3.seq, 0) as tertiary_barrier_status  from well w,
(
select well_id, setdate, welltype, flowtype, row_number() over(partition by well_id order by setdate desc) seq  from wellinfo
) wi,
(
select well_id, setdate, life_cycle_alias_id,remark, row_number() over(partition by well_id order by setdate desc) seq  from life_cycle
) lc,
(
select well_id, setdate, row_number() over(partition by well_id order by setdate desc) seq  from completion
) c1,
(
select id, well_id, setdate, integrity_status, summary, remark, row_number() over(partition by well_id order by setdate desc) seq  from integrity
) i,
(
select id, well_id, setdate,remark, row_number() over(partition by well_id order by setdate desc) seq from notes where notes_type_id = 102
) d,
(
select id, well_id, setdate,heading, row_number() over(partition by well_id order by setdate desc) seq from notes where notes_type_id = 51
) d2,
(
select id, well_id, setdate,annulus_a, row_number() over(partition by well_id order by setdate desc) seq from reading_frequency
) rf,
(
select aa.id, aa.well_id, aa.setdate, row_number() over(partition by aa.well_id order by aa.setdate desc) seq from failure aa, failure_type bb where aa.failure_type_id = bb.id and bb.barrier_order_id = 1 and aa.resolved_date is null
) f1,
(
select aa.id, aa.well_id, aa.setdate, row_number() over(partition by aa.well_id order by aa.setdate desc) seq from failure aa, failure_type bb where aa.failure_type_id = bb.id and bb.barrier_order_id = 2 and aa.resolved_date is null
) f2,
(
select aa.id, aa.well_id, aa.setdate, row_number() over(partition by aa.well_id order by aa.setdate desc) seq from failure aa, failure_type bb where aa.failure_type_id = bb.id and bb.barrier_order_id = 3 and aa.resolved_date is null
) f3
where w.id = wi.well_id(+) and w.id = lc.well_id(+) and w.id = c1.well_id(+) and w.id = i.well_id(+) and w.id = d.well_id(+) and w.id = d2.well_id(+) and w.id = rf.well_id(+) and w.id = f1.well_id(+) and w.id = f2.well_id(+) and w.id = f3.well_id(+)
and (wi.seq = 1 or wi.seq is null) and (lc.seq = 1 or lc.seq is null) and (c1.seq = 1 or c1.seq is null) and (i.seq = 1 or i.seq is null) and (d.seq = 1 or d.seq is null) and (d2.seq = 1 or d2.seq is null) and (rf.seq = 1 or rf.seq is null) and (f1.seq = 1 or f1.seq is null) and (f2.seq = 1 or f2.seq is null) and (f3.seq = 1 or f3.seq is null)
) a, well_type wt, flow_type ft, life_cycle_alias lca, integrity_status i2, rv_well_infrastructure w2
where a.welltype = wt.id(+)
and a.flowtype = ft.id(+)
and a.life_cycle_alias_id = lca.id(+)
and a.integrity_status = i2.id(+)
and a.well_id = w2.well_id
order by 1,2,4
GO
IF OBJECT_ID('VIEW_MANUAL_PRESSURE_READING', 'V') IS NOT NULL
    DROP VIEW VIEW_MANUAL_PRESSURE_READING;
GO
CREATE VIEW VIEW_MANUAL_PRESSURE_READING as
select d.well_name,
          d.VALUE_DATETIME,
          max(case when d.DESCRIPTION ='A-annulus pressure' then  d.value end) as AnnulusA_Value,
          max(case when d.DESCRIPTION ='B-annulus pressure' then  d.value end) as AnnulusB_Value,
          max(case when d.DESCRIPTION ='C-annulus pressure' then  d.value end) as AnnulusC_Value,
          max(case when d.DESCRIPTION ='D-annulus pressure' then  d.value end) as AnnulusD_Value,
          max(case when d.DESCRIPTION ='Wellhead pressure' then  d.value end) as Wellheadpressure_Value,
          max(case when d.DESCRIPTION ='Wellhead shut-in pressure' then  d.value end) as Wellheadshutinpressure_Value
      from (SELECT w.name AS well_name,
                   gt.DESCRIPTION,
                   sd.value_datetime,
                   sd.value
            FROM sensor_data sd
                     JOIN sensor s ON s.id = sd.sensor_id
                     join WELL_SECTION ws on s.WELL_SECTION_ID = ws.ID
                     join GAUGE_TYPE gt On s.WIMS_GAUGE_TYPE = gt.ID
                     join WELL w on ws.WELL_ID = w.ID and sd.VALUE_DATETIME >'01-JAN-0001')
      d
      group by d.well_name, d.VALUE_DATETIME
      order by 1,2;
GO