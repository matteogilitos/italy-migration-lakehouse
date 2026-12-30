from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[2]
SILVER = ROOT / "data" / "silver"
GOLD = ROOT / "data" / "gold"


def main():
    GOLD.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect()
    for name in ["fact_reddito_comune", "dim_comune"]:
        path = (SILVER / f"{name}.parquet").as_posix()
        con.execute(f"CREATE VIEW {name} AS SELECT * FROM read_parquet('{path}')")

    sql = (ROOT / "sql" / "reddito_provincia.sql").read_text(encoding="utf-8")
    df = con.execute(sql).df()

    out = GOLD / "reddito_provincia.parquet"
    df.to_parquet(out, index=False)
    print(df.head(5).to_string(index=False))
    print(df.tail(5).to_string(index=False))
    print("righe:", len(df), "->", out)


if __name__ == "__main__":
    main()