-- DuckDB: execute from repository root.
-- Exact rational rounding from integer tenths; never sum indices.
WITH scaled AS (
 SELECT *, CAST(round(oct_2019*10) AS BIGINT) AS b,
 CAST(round(oct_2025*10) AS BIGINT) AS p,
 CAST(round(oct_2026*10) AS BIGINT) AS l
 FROM read_csv_auto('data/official_october_comparisons.csv')
)
SELECT series_group,dimension,oct_2019,oct_2025,oct_2026,
 sign(l-b)*((abs(l-b)*20000+b)//nullif(2*b,0))/100.0 AS change_vs_2019_pct,
 sign(l-p)*((abs(l-p)*20000+p)//nullif(2*p,0))/100.0 AS change_vs_2025_pct
FROM scaled ORDER BY series_group,dimension;
