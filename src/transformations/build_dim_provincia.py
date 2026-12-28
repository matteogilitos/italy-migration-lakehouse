from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[2]
SQL_FILE = ROOT / "sql" / "dim_provincia.sql"
OUT = ROOT / "data" / "silver" / "dim_provincia.parquet"


def build():
    query = SQL_FILE.read_text(encoding="utf-8").replace(
        "data/silver/dim_comune.parquet",
        (ROOT / "data" / "silver" / "dim_comune.parquet").as_posix(),
    )
    rel = duckdb.sql(query)
    rel.write_parquet(OUT.as_posix())
    return rel


if __name__ == "__main__":
    print(build().df())