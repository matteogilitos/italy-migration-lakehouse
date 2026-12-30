# Italy Migration Lakehouse

Data pipeline on Italian open data (ISTAT, MEF, Agenzia delle Entrate OMI)
to study how income and housing costs relate to internal and international
migration across municipalities, provinces and regions.

## Research question
How much do income and housing costs explain migration flows between
provinces, large cities and abroad?

## Status
v0.3 - ISTAT and MEF income data ingested and cleaned, with a first descriptive analysis. Work in progress.

- Bronze: ISTAT municipality list, MEF IRPEF income by municipality (tax year 2024)
- Silver: `dim_comune`, `dim_provincia`, `fact_reddito_comune`
- Gold: `reddito_provincia` (average income per taxpayer by province), built with DuckDB SQL

Next: migration flows (ISTAT), housing costs (OMI), education and university data, maps.

## First result
![Average income by province](docs/reddito_provincia.png)

Descriptive only: it says nothing about migration yet.

## How to run
Tested on Windows PowerShell 5.1 with Python 3.13.

```powershell
git clone https://github.com/matteogilitos/italy-migration-lakehouse.git
cd italy-migration-lakehouse
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install pandas pyyaml requests pyarrow duckdb matplotlib

python src/ingestion/download_sources.py
python src/transformations/build_dim_comune.py
python src/transformations/build_dim_provincia.py
python src/transformations/build_fact_reddito_comune.py
python src/analysis/reddito_provincia.py
python src/analysis/plot_reddito_provincia.py
```

Data is generated locally in `data/` and is not stored in the repository. Downloads skip existing files (`--force` to redo).

## Data limitations
- MEF income is individual (not household) and refers to the taxpayer's residence, not workplace.
- The average is per taxpayer with an income, not per resident; values hidden by MEF for privacy are kept as missing, not set to zero.
- 5,305 taxpayers with a missing or invalid municipality (2024) are excluded.
- Only tax year 2024 so far; no adjustment for cost of living.
- ISTAT municipality list reflects the current territorial structure; mergers may affect older data.
- Sources are joined by codes, not names.
