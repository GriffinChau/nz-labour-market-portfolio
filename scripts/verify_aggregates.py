import csv, json
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
root = Path(__file__).resolve().parents[1]
m = json.loads((root / "data/portfolio_metrics.json").read_text())
def read(name):
    with (root / "data" / name).open(newline="") as f:
        return list(csv.DictReader(f))
r = read("official_october_comparisons.csv")
assert len(r) == 31 and len({(x["series_group"], x["dimension"]) for x in r}) == 31
for x in r:
    for year in (2019, 2025):
        d = ((Decimal(x["oct_2026"]) / Decimal(x[f"oct_{year}"]) - 1) * 100).quantize(Decimal(".01"), rounding=ROUND_HALF_UP)
        assert d == Decimal(x[f"change_vs_{year}_pct"])
a = read("experience_summary.csv")
assert sum(int(x["observations"]) for x in a) == m["jd_observations"] == 224
assert sum(m[k] for k in ("explicit_zero", "experience_required", "strict_unresolved")) == 224
matrix = read("title_experience_matrix.csv")
assert all(sum(int(x[k]) for k in ("explicit_zero", "required", "unresolved")) == int(x["total"]) for x in matrix)
assert [sum(int(x[k]) for x in matrix) for k in ("explicit_zero", "required", "unresolved", "total")] == [4, 16, 204, 224]
assert sum(m["ai_outcomes"].values()) == m["ai_assessed"] == 20
assert m["ai_selected"] == 100
assert m["actual_index_cells"] == 93
groups = read("employer_group_summary.csv")
assert sum(int(x["ordinary_observations"]) for x in groups) == m["ordinary_listings"] == 865
assert m["all_nz_signals"] - m["ordinary_listings"] == 51
assert m["unresolved_location_records"] == 645 and m["retained_records"] == 2034
print("PASS: 31 index comparisons, 224 JD observations, title matrix and AI outcomes reconcile.")
