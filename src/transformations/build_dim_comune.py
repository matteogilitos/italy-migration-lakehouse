from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "istat_comuni.csv"
OUT = ROOT / "data" / "silver" / "dim_comune.parquet"

COLUMNS = {
    0: "cod_regione",
    1: "cod_uts",
    2: "cod_provincia",
    4: "cod_comune",
    6: "nome_comune",
    9: "ripartizione",
    10: "regione",
    11: "nome_uts",
    12: "tipo_uts",
    13: "capoluogo",
    14: "sigla",
    19: "cod_catastale",
    25: "nuts3_2024",
}

TIPO_UTS = {
    "1": "Provincia",
    "2": "Provincia autonoma",
    "3": "Città metropolitana",
    "4": "Libero consorzio di comuni",
    "5": "Unità non amministrativa",
}

def build():
    df = pd.read_csv(RAW, sep=";", encoding="latin-1", dtype=str, keep_default_na=False)
    assert df.shape[1] == 26, "Il file ISTAT ha cambiato struttura"
    assert df.columns[4].startswith("Codice Comune formato alfanumerico")
    df = df.iloc[:, list(COLUMNS)].copy()
    df.columns = list(COLUMNS.values())
    df = df.apply(lambda s: s.str.strip())
    df["tipo_uts_desc"] = df["tipo_uts"].map(TIPO_UTS)
    assert df["tipo_uts_desc"].notna().all(), "Codice tipo_uts sconosciuto"
    df["capoluogo"] = df["capoluogo"] == "1"
    assert df["cod_comune"].is_unique, "Codici comune duplicati"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(OUT, index=False)
    return df


if __name__ == "__main__":
    out = build()
    print(out.shape)
    print(out.head())