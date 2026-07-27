# Executive findings

The synthetic July cohort contains 1,200 participants across four program types. Placement is strongest in Career Pathways and weakest in Supported Employment, which makes program-level drilldown more useful than a single organization-wide outcome card.

Pipeline health is high but not perfect: three modeled ADF runs failed out of 60. The data-quality trend shows two clear exception dates, so a green dashboard card without validation context could overstate reliability.

## Recommended operating decisions

1. Publish a placement-rate card with participant count and average wage—not rate alone—to prevent small-cohort overinterpretation.
2. Gate semantic-model refresh on the four SQL checks; alert the data steward on high-severity quality exceptions before leaders consume a refreshed card.
3. Review the failed ADF runs and exception dates weekly with IT and program operations; measure recovery time and repeat-rule failures.
