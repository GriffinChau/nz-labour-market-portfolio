# NZ Labour Market Intelligence

**Independent Business Analysis and Data Analytics case study**

New Zealand, December 2026.

A decision-support prototype that combines official labour advertising indices, employer listing audits, explicit experience-requirement analysis and an AI-assisted review pilot. The objective is to help career advisers and workforce analysts identify where demand has changed, what the evidence says about entry barriers, and which decisions require further validation.

**Explore the case study:** [Business problem](#1-business-problem), [descriptive analysis](#3-descriptive-analysis-and-insights), [recommendations](#4-recommendations-and-release-roadmap), [Power BI model](#5-technical-implementation) and [validation](#6-requirements-validation-and-governance).

**[View the full Power BI report (PDF)](reports/NZ_Labour_Market_Intelligence_Report.pdf)**

**[Download the editable Power BI project (ZIP)](powerbi/NZ_Labour_Market_Intelligence_PowerBI.zip)**

[Explore the website case study](https://griffinchau.pages.dev/#project/nz-labour-market) or [browse the report files](reports/).

![Executive summary of audited evidence](assets/project-overview.svg)

*Existing data-derived portfolio visual, reused unchanged from the research project. It is a static summary, not a Power BI screenshot.*

## 1. Business problem

A single headline about a weak labour market is insufficient for a career adviser or workforce analyst. Advertising demand can differ by industry, occupation and region. Job titles do not establish mandatory experience, and missing requirements do not establish eligibility. Combining these signals without preserving their definitions can produce misleading guidance.

**Objective:** develop an evidence-based analytical prototype to support sector investigation, experience-requirement review and data-quality prioritisation.

| Stakeholder persona | Information need | Decision supported |
|---|---|---|
| Career adviser | Relative demand movements and explicit requirements | Prioritise investigation of realistic pathways, subject to candidate qualifications |
| Workforce analyst | Comparable series, transparent denominators and coverage | Identify diverging segments and evidence gaps |
| Product owner | Quality controls and explainable classification | Decide which capabilities are ready for descriptive use and which need validation |

These are analyst-defined stakeholder personas and requirements, not evidence of actual client interviews or commissioned implementation.

**Research boundary:** the original question of whether Junior demand has declined faster than Senior demand remains open. The available historical indices do not identify career stage, and current employer observations cannot reconstruct historical new-ad counts.

## 2. Evidence scope and KPI definitions

| Evidence | Size | Interpretation |
|---|---:|---|
| Official MBIE audit | 25,558 rows | 7,254 monthly and 18,304 quarterly normalised index observations audited in the research pipeline |
| Official comparison model | 93 index cells | 31 series/dimension pairs across October 2019, 2025 and 2026 |
| Employer inventory | 865 ordinary observations | Listing-only snapshot across 45 complete boards, 15 mapped divisions and an unmapped group |
| All NZ board signals | 916 | Includes 51 excluded nonordinary title signals; not additional to the 865 |
| Location quality | 645 / 2,034 | Unresolved location among all retained board records, not among confirmed NZ listings |
| Explicit JD review | 224 | Purposive nonempty JD observations from 12 boards |
| Semantic AI pilot | 20 / 100 | Separate OpenJobData sample; 20 assessed, 80 unassessed |

The official indices describe relative advertising movements, not headcounts. Employer inventories are snapshots, not new-ad flows. JD and AI samples are separate and may overlap other evidence; never add them to estimate total market demand.

Download the [official comparison data](data/official_october_comparisons.csv), [portfolio metrics](data/portfolio_metrics.json) and [experience data](data/experience_summary.csv).

## 3. Descriptive analysis and insights

### 3.1 Advertising demand: uneven recovery rather than a single market trend

![Official labour demand context](assets/official-labour-demand.svg)

*Existing static data-derived visual. Selected October comparisons within each series.*

| Industry / series | Oct 2019 | Oct 2025 | Oct 2026 | vs 2019 | vs 2025 |
|---|---:|---:|---:|---:|---:|
| National total | 147.0 | 103.4 | 103.5 | -29.59% | +0.10% |
| IT | 67.6 | 35.1 | 28.7 | -57.54% | -18.23% |
| Health care | 232.7 | 236.7 | 248.8 | +6.92% | +5.11% |
| Manufacturing | 263.3 | 167.2 | 184.3 | -30.00% | +10.23% |
| Construction | 258.7 | 170.1 | 182.5 | -29.45% | +7.29% |
| Education | 243.6 | 251.7 | 178.6 | -26.68% | -29.04% |
| Primary | 334.8 | 298.9 | 328.4 | -1.91% | +9.87% |

**Descriptive result.** Nine of ten industry series were below October 2019; seven increased against October 2025. IT continued to weaken while manufacturing, construction and primary advertising recovered year-on-year. Health care was the only industry in this comparison above the 2019 benchmark. The difference between IT and health care long-window percentage changes is 64.46 percentage points.

**Insight.** A nearly flat national year-on-year index masks opposing sector movements. A short-term recovery does not necessarily restore earlier demand: manufacturing improved by 10.23% year-on-year yet remained 30.00% below 2019. These observations identify investigation priorities, not causes or hiring probabilities.

**Recommendation.** Maintain both a long-window benchmark and a year-on-year comparison in the decision dashboard. For IT, investigate occupation-specific requirements and candidate pathways rather than assuming a general recovery. For improving sectors, validate the actual role mix and qualifications before redirecting career guidance. Use comparable monthly observations for subsequent monitoring; three October snapshots are not a continuous trend.

### 3.2 Occupation, geography and skill: segmentation changes the interpretation

| Segment | Selected series | vs Oct 2019 | vs Oct 2025 |
|---|---|---:|---:|
| Occupation | Labourers | -48.48% | -2.00% |
| Occupation | Sales Workers | -45.72% | -3.83% |
| Occupation | Managers | -26.76% | +4.62% |
| Occupation | Technicians and Trades Workers | -20.60% | +14.21% |
| Region | Auckland | -49.69% | -4.84% |
| Region | Wellington | -40.55% | -4.45% |
| Region | Canterbury | -4.33% | +8.39% |
| Region | South Island Other | +4.84% | +13.11% |
| Skill | Low-Skilled | -41.63% | -4.31% |
| Skill | Semi-Skilled | -18.61% | +15.35% |

**Descriptive result.** The Auckland index was nearly half below its October 2019 level, whereas South Island Other was above its benchmark. Technicians and trades workers improved year-on-year while sales workers and labourers declined.

**Insight.** Geography and occupation matter independently of industry. However, these are separate published index series, not an industry-by-region cross-tab. Occupational skill classification is not individual experience or seniority. Managers cannot be substituted for all Senior jobs, and low-skilled roles cannot be substituted for Junior jobs.

**Recommendation.** Provide independent series selectors and clearly label comparison periods. Treat regional mobility and skills-transition pathways as investigation hypotheses. Collect comparable cross-classified new-ad data before recommending specific sector-region combinations or drawing career-stage conclusions.

### 3.3 Employer inventory: sample composition and concentrated location-quality risk

| Employer group | Ordinary observations | Share of 865 |
|---|---:|---:|
| Professional, scientific and technical | 212 | 24.5% |
| Health care and social assistance | 130 | 15.0% |
| Retail trade | 109 | 12.6% |
| Manufacturing | 86 | 9.9% |
| Accommodation and food services | 74 | 8.6% |
| Utilities | 56 | 6.5% |
| Unmapped | 49 | 5.7% |
| Other groups | 149 | 17.2% |

**Descriptive result.** The three largest employer groups contribute 451 of 865 ordinary observations (52.1%). Of 2,034 retained board records, 645 have unresolved locations (31.7%). Rocket Lab accounts for 480 of those unresolved records (74.4% of the unresolved pool), with 480 of its 556 retained records unresolved (86.3%).

**Insight.** The inventory is concentrated in the sampled employer groups and location-quality issues are not distributed evenly. The location defect is a practical review priority, not proof that unresolved records are NZ jobs or that one employer has poor hiring practices. The employer-group classification is provisional and is not a direct mapping to the MBIE industry index.

**Recommendation.** Begin with the source and location parsing for the largest unresolved contributor; examine structured location fields and ambiguous remote/multi-location values. Track unresolved count and rate by source, preserve unknowns, and rerun reconciliation before changing inclusion rules. Review the 49 unmapped ordinary observations separately. Expand coverage only where source permissions and deduplication are established.

A sensitivity illustration: if all 480 currently unresolved Rocket Lab records could be resolved correctly, with the retained denominator unchanged, the remaining unresolved rate would be 165 / 2,034 = 8.1%. This is a conditional upper-bound improvement scenario, not an observed result or a promise of successful resolution.

### 3.4 Experience accessibility: missing evidence is the primary barrier to interpretation

![Experience accessibility and AI review](assets/experience-accessibility.svg)

*Existing static summary reused unchanged. The explicit wording and semantic AI samples have different denominators.*

| Explicit wording category | Observations | Share of 224 |
|---|---:|---:|
| Explicit zero | 4 | 1.8% |
| Experience required | 16 | 7.1% |
| Preferred only | 2 | 0.9% |
| Ambiguous | 79 | 35.3% |
| Unknown | 123 | 54.9% |
| **Total** | **224** | **100.0%** |

Strict resolution = (4 + 16) / 224 = 8.9%; strict unresolved = (2 + 79 + 123) / 224 = 91.1%.

| Title stage | Explicit zero | Required | Unresolved | Total |
|---|---:|---:|---:|---:|
| Graduate | 4 | 0 | 1 | 5 |
| Junior | 0 | 1 | 1 | 2 |
| Senior | 0 | 0 | 21 | 21 |
| Lead | 0 | 1 | 2 | 3 |
| Manager | 0 | 5 | 41 | 46 |
| Director | 0 | 3 | 7 | 10 |
| Unknown | 0 | 6 | 131 | 137 |
| **Total** | **4** | **16** | **204** | **224** |

**Descriptive result.** All four explicit-zero observations occur in the Graduate group. Only two Junior-title observations were reviewed. The Unknown title group contains 137 of 224 observations (61.2%). The strict rule leaves even all 21 Senior-title observations unresolved.

**Insight.** Title stage and explicit requirements are distinct attributes. The low resolution rate does not mean 91.1% of jobs require experience, nor does the zero count prove that only four jobs are accessible. The small, purposive cohorts do not support population-level accessibility estimates.

**Recommendation.** Establish separate fields for title, mandatory experience, preferred experience and inferred accessibility. Route unknown and ambiguous records to evidence review; require a supporting passage for any explicit classification. Prioritise independently labelled samples and monitor the resolution rate alongside false-positive and false-negative errors. Do not improve the apparent resolution rate by forcing guesses.

### 3.5 AI-assisted review: a bounded prototype, not a validated decision engine

| Pilot measure | Count | Denominator |
|---|---:|---|
| Selected | 100 | Selected sample |
| Assessed | 20 | 20% of selected |
| Unassessed | 80 | 80% of selected |
| Likely accessible | 9 | 45% of assessed |
| Likely experienced | 7 | 35% of assessed |
| Uncertain | 4 | 20% of assessed |

**Descriptive result.** The separate Qwen3 4B pilot produced 20 provisional classifications within the processing budget, with four uncertain outputs. It did not assess the remaining 80 selected records.

**Insight.** The pilot demonstrates the feasibility of an evidence-aware review workflow on a limited sample. It does not establish accuracy, representativeness or an improvement over the explicit wording method, because the two pilots are not a matched evaluation dataset. Completion is a throughput metric, not accuracy.

**Recommendation.** Use the AI output to prioritise analyst review, preserve evidence references and permit abstention. Benchmark throughput and independently labelled precision/recall before scaling. Treat human confirmation as a release gate; never use the provisional label as an automated eligibility decision.

## 4. Recommendations and release roadmap

| Priority | Evidence-driven action | Suggested acceptance indicator | Decision |
|---|---|---|---|
| P1 | Resolve location parsing and unmapped employer classification | Reconcile retained/confirmed/unresolved totals; report change in unresolved rate without invented locations | Review before expanding coverage |
| P1 | Build independent experience labels and resolve ambiguity | Proposed minimum 100 labels with at least 20 early/advanced examples each; report per-class precision/recall and abstentions | Block automated classification until validated |
| P2 | Maintain sector, occupation and regional comparisons | Reproducible within-series comparisons and clearly identified periods | Release descriptive dashboard |
| P2 | Obtain comparable historical new-ad counts by career stage | Validated posting date, NZ geography, source comparability, deduplication and consistent title/experience rules | Block historical Junior/Senior conclusion |
| P3 | Expand the AI pilot only after validation | Report processed/selected, throughput, errors and review cost | Controlled review pilot |

The numerical validation target above is a proposed next-stage gate, not an achieved result. No organisational savings, hiring impact or causal effect is claimed. The main business value is a structured decision process that exposes uncertainty rather than concealing it.

## 5. Technical implementation

### Data flow

```mermaid
flowchart LR
 A[MBIE indices] --> D[Python normalization and audits]
 B[Employer board snapshots] --> D
 C[Separate JD and AI pilots] --> D
 D --> E[DuckDB aggregate reconciliation]
 E --> F[Power Query import tables]
 F --> G[Power BI semantic model and DAX]
 G --> H[Seven-page report and decision controls]
```

Distinct evidence grains remain separate throughout the pipeline.

### Semantic model

![Actual Power BI Desktop Model View](assets/powerbi-model-view.webp)

*Original Power BI Desktop screenshot supplied by the project owner, unchanged.*

| Design feature | Implementation |
|---|---|
| Schema | Fact constellation with 8 dimensions and 7 facts |
| Relationships | 17 active one-to-many, single-direction relationships; no direct fact-to-fact joins |
| Measures | 68 explicit DAX measures in the final supplied source |
| Model import | Embedded aggregate Power Query tables; 93 actual index observations |
| Governance | Unknown values and separate denominators retained; no index summation |

| Fact | Grain |
|---|---|
| FactOfficialIndex | One series/dimension and October period per run |
| FactListingInventory | Ordinary listing subtotal by employer division |
| FactBoardCoverage | One employer board inventory observation per run |
| FactExperience | Aggregated board/title/wording cell |
| FactAIReview | Aggregate assessed outcome category |
| FactAIProgress | AI run selected/assessed counts |
| FactSourceAudit | Official source-frequency audit total |

Technical references: [detailed star schema](powerbi/STAR_SCHEMA.md), [DAX definitions](powerbi/measures.dax), [DAX QA queries](powerbi/QA_queries.dax) and [SQL](sql/index_comparisons.sql).

### Report walkthrough

The final Power BI Desktop report has seven pages: Executive Summary; Labour Demand Intelligence; Career Level & Experience Analysis; AI Classification & Review Workflow; Employer & Industry Intelligence; Data Quality & Governance; Employer Board Detail. The final seven-page PDF exported from the supplied Desktop project has been visually reviewed; headline figures reconcile, and the board appendix is sorted by NZ signals. The [published Power BI report (PDF)](reports/NZ_Labour_Market_Intelligence_Report.pdf) provides the full seven-page presentation. Existing summary visuals above are data-derived, not report screenshots. The owner-published [native Power BI project (ZIP)](powerbi/NZ_Labour_Market_Intelligence_PowerBI.zip) contains the report and semantic model. Extract the entire archive, open `NZLabourMarket/NZLabourMarket.pbip` in Power BI Desktop and refresh if needed. Source-specific reuse terms remain applicable; publication by the project owner does not establish unrestricted third-party redistribution rights.

## 6. Requirements, validation and governance

| ID | Requirement | Acceptance evidence / boundary |
|---|---|---|
| BR01 | Interpret demand within comparable series | 31 October comparison pairs; no index summation |
| FR01 | Separate group comparison and detail selection | Seven-page Desktop render confirms report presentation; full interaction UAT remains separate |
| FR02 | Analyse title and explicit wording independently | Matrix reconciles to 224 observations |
| FR03 | Expose AI outcomes and unassessed records | 100 selected, 20 assessed, 9/7/4 outcomes |
| DR01 | Preserve evidence grain | 15 tables, 17 relationships, aggregate-only public data |
| DR02 | Surface unresolved data | 31.7% location unresolved and 91.1% strict wording unresolved |
| NFR01 | Provide readable reviewer material | Existing summary visuals and original model screenshot |
| NFR02 | Protect source data | No raw JD, private trial, credentials or private development history published |
| BR02 | Establish historical career-stage trend | Blocked by missing comparable historical evidence |

**Reproduce released arithmetic:** from the repository root, run `python scripts/verify_aggregates.py` using Python 3. The SQL example independently derives within-series index comparisons in DuckDB. This verifies the public aggregate calculations, not original acquisition or model accuracy. The private pipeline previously passed 125 unit tests; those tests are not a substitute for public-package or Desktop runtime validation.

**Source register**

| Evidence | Source and provenance |
|---|---|
| Official index | [MBIE Jobs Online](https://www.mbie.govt.nz/business-and-employment/employment-and-skills/labour-market-reports-data-and-analysis/jobs-online), audit 46761277838 |
| Employer inventory | Internal audit 46759702520 |
| Explicit JD wording | Internal audits 46763034991 and 46764085759 |
| AI pilot | [OpenJobData publisher](https://huggingface.co/datasets/scholarweave/Jobs-Dataset-v2), internal audit 46773408664 |

Internal run IDs are provenance references, not public downloads. The underlying source rights remain applicable; public visibility of a job advertisement does not imply unrestricted redistribution. The public edition contains selected aggregate outputs and owner-approved visuals, not raw descriptions or commercial trial data.

**Release decision:** suitable for descriptive evidence exploration and portfolio demonstration. Not suitable for automated candidate eligibility, national prevalence estimation, causal conclusions or historical Junior-versus-Senior trend claims.
