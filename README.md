# Workforce Outcomes Data Quality Command Center

## Motivation

Workforce outcomes are only useful to program leaders when they are timely, interpretable, and trustworthy. This project demonstrates an operating model for pairing outcome cards with pipeline and validation context, so leadership can act on the metric rather than debate its provenance.

## What this project is

A focused analytics workbench that models an Azure Data Factory → Azure SQL → Power BI pathway for participant outcomes. It includes source-style datasets, quality controls, reproducible Python analysis, leader-facing KPI outputs, and an executive decision memo.

## Why this problem matters

A placement-rate card can look healthy even when an upstream refresh failed or an outcome rule has exceptions. Joining mission outcomes with operational health provides a more responsible view for program and IT leaders.

## Data or evidence used

Five deterministic synthetic source tables model intake, enrollment, employment outcomes, ADF run history, and data-quality results (1,200 participant records plus operating logs). The repository intentionally makes no claim about any real organization’s participants or performance. See [the data dictionary](data_dictionary.md).

## Outputs and evidence

**Program outcome view** — compare placement rates by service program before allocating manager review time.

![Program placement rate by service program](docs/images/program-placement-rate.png)

**Quality-monitoring view** — expose exception days against a 99.5% operating target before certifying dashboard refreshes.

![Daily data-quality pass rate](docs/images/quality-pass-rate-trend.png)

**Leadership cards** — keep pipeline success, quality pass rate, and placement rate together in an executive-ready operating snapshot.

![Leadership operational KPI cards](docs/images/leadership-kpi-cards.png)

## How the project works

1. ADF-style run history and source extracts land in Azure SQL-shaped tables.
2. SQL checks detect duplicate outcomes, invalid chronology, and wage outliers.
3. A certified semantic model produces program-level Power BI cards. Suggested DAX is documented in the [analysis plan](analysis/analysis_plan.md).
4. The generated outputs provide an inspectable starting point for a Power BI dashboard and IT/data-steward review.

## What the analysis says

The program-level view separates outcome differences that an aggregate placement card would conceal. The modeled run history includes three failed runs, while quality monitoring identifies exception dates; both should be visible in the reporting operating rhythm. Read the [executive findings](analysis/executive_findings.md).

## Recommendations

- Certify the semantic model only after the SQL controls pass and surface validation status beside leader-facing cards.
- Report placement with participant count and average hourly wage for decision context.
- Establish weekly IT/program review of failed refreshes, quality exceptions, and their recovery time.

## Repository structure

```text
data/                 source-style synthetic extracts
analysis/             plan, SQL checks, findings, generated CSVs
scripts/              reproducible generator and analysis
docs/images/          rendered analytical evidence
```

## How to run or inspect

```bash
python3 -m pip install -r requirements.txt
python3 scripts/build_outcomes_workbench.py
```

Inspect `analysis/outputs/` for KPI, program, and rule summaries. Azure SQL-compatible controls are in `analysis/sql/quality_checks.sql`.

## Caveats and limitations

This is a synthetic scenario, not a production dashboard or a connection to Azure. It demonstrates model, pipeline, and quality-monitoring design; thresholds, data ownership, access controls, and Power BI refresh schedules require stakeholder validation before implementation.
