# Data dictionary

| Table | Grain | Key fields | Purpose |
|---|---|---|---|
| `participant_intake.csv` | one participant intake | `participant_id` | intake date and service region |
| `program_enrollment.csv` | one participant enrollment | `enrollment_id`, `participant_id` | program assignment and service exposure |
| `employment_outcomes.csv` | one participant outcome | `outcome_id`, `participant_id` | completion, placement, wage, outcome date |
| `adf_pipeline_runs.csv` | one ADF pipeline execution | `run_id` | freshness and load reliability monitoring |
| `quality_monitor_results.csv` | one rule/day result | `check_id` | validation coverage, failures, severity |

All rows are deterministic synthetic data created for demonstration. They do not represent Goodwill of Orange County participants, programs, finances, or internal systems.
