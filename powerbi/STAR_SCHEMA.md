# Fact constellation and semantic model

8 dimensions, 7 fact tables, 17 active 1:* single-direction relationships, 68 explicit DAX measures. All tables use embedded audited aggregate import queries. No fact-to-fact or many-to-many relationships.

```mermaid
flowchart LR
    DimRun --> FactOfficialIndex
    DimRun --> FactListingInventory
    DimRun --> FactBoardCoverage
    DimRun --> FactExperience
    DimRun --> FactAIReview
    DimRun --> FactAIProgress
    DimRun --> FactSourceAudit
    DimSeries --> FactOfficialIndex
    DimPeriod --> FactOfficialIndex
    DimDivision --> FactListingInventory
    DimDivision --> FactBoardCoverage
    DimDivision --> FactExperience
    DimBoard --> FactBoardCoverage
    DimBoard --> FactExperience
    DimTitleStage --> FactExperience
    DimExperience --> FactExperience
    DimAIOutcome --> FactAIReview
```

| Table | Rows | Grain |
|---|---:|---|
| DimRun | 4 | One audited evidence run; audit date is not publication date. |
| DimPeriod | 3 | Three discrete October snapshots; not a contiguous calendar. |
| DimSeries | 31 | One unique MBIE monthly series and dimension pair; independent of employer industry. |
| DimDivision | 17 | Provisional employer division; K includes zero-listing boards, U is unmapped. |
| DimBoard | 45 | One actual board identifier; board is not necessarily a unique employer. |
| DimTitleStage | 7 | Observed title stage, not experience. |
| DimExperience | 5 | Explicit wording category; missing or preferred-only is not zero. |
| DimAIOutcome | 3 | Provisional semantic labels among assessed JDs only. |
| FactOfficialIndex | 93 | One actual index cell per series/dimension and October period. |
| FactListingInventory | 16 | One ordinary listing subtotal by division; no board-level ordinary split. |
| FactBoardCoverage | 45 | One board in inventory run; NZCount includes nonordinary signals. |
| FactExperience | 71 | One actual aggregated board/title/wording cross-tab cell, not one individual JD. |
| FactAIReview | 3 | One aggregate semantic label category for assessed records. |
| FactAIProgress | 1 | One run progress observation; separate from outcomes. |
| FactSourceAudit | 2 | One official source-frequency audit total; full historic rows not loaded. |

## Relationship matrix

Filters flow from dimension to fact. Integer surrogate keys and raw numeric fact fields are hidden.

| One side | Many side | Foreign key | Cardinality |
|---|---|---|---|
| DimRun | FactOfficialIndex | RunKey | 1:* |
| DimRun | FactListingInventory | RunKey | 1:* |
| DimRun | FactBoardCoverage | RunKey | 1:* |
| DimRun | FactExperience | RunKey | 1:* |
| DimRun | FactAIReview | RunKey | 1:* |
| DimRun | FactAIProgress | RunKey | 1:* |
| DimRun | FactSourceAudit | RunKey | 1:* |
| DimSeries | FactOfficialIndex | SeriesKey | 1:* |
| DimPeriod | FactOfficialIndex | PeriodKey | 1:* |
| DimDivision | FactListingInventory | DivisionKey | 1:* |
| DimDivision | FactBoardCoverage | DivisionKey | 1:* |
| DimDivision | FactExperience | DivisionKey | 1:* |
| DimBoard | FactBoardCoverage | BoardKey | 1:* |
| DimBoard | FactExperience | BoardKey | 1:* |
| DimTitleStage | FactExperience | TitleKey | 1:* |
| DimExperience | FactExperience | ExperienceKey | 1:* |
| DimAIOutcome | FactAIReview | OutcomeKey | 1:* |

## Filter and aggregation behavior

Index measures return blank unless one series/dimension and one period are selected. Fixed October comparisons remove the period filter; no continuous date intelligence. MBIE industry/occupation/region/skill categories are not mapped to provisional employer divisions. Board slicers deliberately do not filter the listing inventory (only division subtotals available). Board coverage includes nonordinary signals: 916 versus 865 ordinary; finance K has zero-listing boards, U is unmapped. Experience uses actual aggregate cross-tab cells rather than fabricating individual JD rows. Wording denominator removes only the category filter, retaining board/title/division/run selection. AI progress and outcome are separate grains; outcome filters do not alter progress. 25,558 historical index rows are audit totals; 93 actual index values loaded. No national estimates or historical seniority inference.

## QA and design

Six main pages plus board-detail appendix, Arial regular, white background, teal/coral direction, gray neutral. The report uses a custom theme. See QA_queries.dax for engine checks. Static checks reconcile actual data and references. Desktop refresh, DAX evaluation and rendering require Windows verification.

## V2 presentation layer

Physical tables and relationships unchanged. New measures supply a labelled default IT selection, independent group comparison, exact audit count, observed-cohort matrix zeroes, deterministic Top N rankings, and category/sign colors. The default does not turn an index into an aggregate. Original numerical measures retained. Full interaction UAT pending.

## V2.2 portfolio refinement

Short employer/division labels, exact retained count, AI outcome percentages, location unresolved rate and a redesigned quality/governance page. Original fact rows and all 17 relationships preserved; DimDivision has one additional display-only attribute. Static checks passed; the final seven-page Desktop PDF confirms rendering. Full slicer and live DAX UAT remain separate. The [clean native Power BI project (ZIP)](NZ_Labour_Market_Intelligence_PowerBI.zip) is available. No separate PBIX file is supplied.

![Actual V2.2 Power BI Desktop Model View](../assets/powerbi-model-view.webp)
