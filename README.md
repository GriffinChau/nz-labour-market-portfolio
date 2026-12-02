# NZ Labour Market Intelligence

**Business Analysis & Data Analytics portfolio | Independent New Zealand case study | December 2026**

How can career advisers and workforce analysts interpret labour demand and identify experience barriers without confusing advertising indices, job titles and actual eligibility?

## Start here

| What to see | Link |
|---|---|
| Business findings | [Case study and recommendations](docs/01_business_case.md) |
| Report overview | [Seven-page walkthrough](reports/README.md) |
| Data model and implementation | [Technical overview](powerbi/README.md) |
| Business requirements and QA | [Requirements traceability](docs/02_requirements_and_qa.md) |
| Data and sources | [Evidence register](docs/03_sources_and_limits.md) |

## Key findings

- **Demand differs by industry:** IT advertising index fell 57.54% from October 2019 to October 2026; health care rose 6.92%. These are index movements, not job counts.
- **Experience evidence is incomplete:** 204 of 224 purposively selected JD observations (91.1%) do not resolve the strict explicit zero-versus-required distinction.
- **Location quality needs review:** 645 of 2,034 retained board records (31.7%) have unresolved locations.
- **AI is a review aid:** 20 of 100 selected records assessed; 9 likely accessible, 7 likely experienced and 4 uncertain. No independent accuracy estimate.

## Power BI semantic model

![Actual Power BI Desktop Model View](assets/powerbi-model-view.webp)

8 dimensions, 7 facts, 17 active one-to-many relationships. Separate grains prevent misleading totals. [Model and DAX](powerbi/README.md).

## Methods and scope

Python, SQL/DuckDB, Power Query, DAX, Power BI and a bounded Qwen3 4B semantic review pilot. The prior official index normalization audited 25,558 rows; the portfolio imports 93 actual October values. The employer inventory has 865 ordinary listing observations across 45 complete boards. Samples are separate and not nationally representative. The available evidence cannot establish a historical Junior-versus-Senior trend or causal impact.

The final seven-page Desktop PDF and its direct image exports are prepared for upload. The final Desktop-saved PBIP/PBIX is not included; DAX and model documentation are provided as technical reference. Aggregate verification can be reproduced with `python scripts/verify_aggregates.py`. See [sources and limitations](docs/03_sources_and_limits.md).
