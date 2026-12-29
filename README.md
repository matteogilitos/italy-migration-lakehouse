# Italy Migration Lakehouse

Data pipeline on Italian open data (ISTAT, MEF, Agenzia delle Entrate OMI)
to study how income and housing costs relate to internal and international
migration across municipalities, provinces and regions.

## Research question
How much do income and housing costs explain migration flows between
provinces, large cities and abroad?

## Status
v0.2 - ISTAT municipality list ingested and cleaned into Silver tables. Work in progress.

Done so far:
- Bronze: download of the ISTAT municipality list (`data/raw`)
- Silver: `dim_comune` (one row per municipality) and `dim_provincia` (one row per province or equivalent territorial unit)

Next: MEF income data, ISTAT internal migration data, OMI housing prices.

## How to run
Tested on Windows PowerShell 5.1 with Python 3.13.

```powershell
git clone https://github.com/matteogilitos/italy-migration-lakehouse.git
cd italy-migration-lakehouse
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install pandas pyyaml requests pyarrow duckdb

python src/ingestion/download_sources.py
python src/transformations/build_dim_comune.py
python src/transformations/build_dim_provincia.py
```

Raw and processed data are not stored in the repository (see `.gitignore`).
They are generated locally in `data/raw` and `data/silver`.

## Data limitations
- The ISTAT municipality list reflects the current territorial structure. Municipality mergers and code changes may affect comparisons with older data.
- The `capoluogo` flag identifies provincial capitals, not "large cities". A population source will be added to define large urban centres.
- Some provinces have more than one capital (for example Barletta-Andria-Trani), handled with `STRING_AGG` in `sql/dim_provincia.sql`.
- Joins between sources will use codes, not names, because names differ across sources.
