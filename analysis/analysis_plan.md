# Analysis plan

The workbench models an Azure Data Factory → Azure SQL → Power BI operating path for leader-ready workforce outcomes.

1. Land intake, enrollment, outcome, pipeline-run, and validation-result extracts.
2. Join outcomes to program enrollment by participant ID; report served, completed, placed, and placed-wage measures by program.
3. Monitor ADF run success and row loads alongside daily data-quality validation pass rate.
4. Publish certified Power BI cards only after duplicate, chronology, wage, and mapping controls pass.
5. Route failed/high-severity checks to the data steward; retain failed refresh context for leader transparency.

Suggested DAX measures: `Placement Rate = DIVIDE(SUM(Outcomes[placed_flag]), COUNTROWS(Outcomes))`; `Quality Pass Rate = 1 - DIVIDE(SUM(Quality[failed_records]), SUM(Quality[records_tested]))`.
