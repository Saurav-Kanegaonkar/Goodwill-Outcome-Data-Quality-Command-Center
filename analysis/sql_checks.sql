-- Azure SQL-compatible checks; execute after Azure Data Factory lands source extracts.
-- 1. No duplicate outcome records per participant.
SELECT participant_id, COUNT(*) AS outcome_rows FROM employment_outcomes GROUP BY participant_id HAVING COUNT(*) > 1;

-- 2. Outcomes cannot precede intake.
SELECT o.participant_id FROM employment_outcomes o JOIN participant_intake p ON o.participant_id=p.participant_id
WHERE o.outcome_date IS NOT NULL AND o.outcome_date < p.intake_date;

-- 3. Wage guardrail for placed participants.
SELECT participant_id, hourly_wage FROM employment_outcomes WHERE placed_flag=1 AND (hourly_wage NOT BETWEEN 15 AND 60 OR hourly_wage IS NULL);

-- 4. Power BI semantic-model KPI source.
SELECT e.program_name, COUNT(*) participants, AVG(CAST(o.placed_flag AS float))*100 AS placement_rate,
       AVG(CASE WHEN o.placed_flag=1 THEN o.hourly_wage END) AS avg_hourly_wage
FROM program_enrollment e JOIN employment_outcomes o ON e.participant_id=o.participant_id GROUP BY e.program_name;
