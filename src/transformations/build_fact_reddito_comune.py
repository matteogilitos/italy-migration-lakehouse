import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "mef_irpef_comuni.zip"
DIM = ROOT / "data" / "silver" / "dim_comune.parquet"
OUT = ROOT / "data" / "silver" / "fact_reddito_comune.parquet"

RULES = [
    ("numero contribuenti", "contribuenti"),
    ("fabbricati", "fabbricati"),
    ("lavoro dipendente", "lavoro_dip"),
    ("pensione", "pensione"),
    ("lavoro autonomo", "lavoro_autonomo"),
    ("contabilita' ordinaria", "imprenditore_ord"),
    ("contabilita' semplificata", "imprenditore_semp"),
    ("partecipazione", "partecipazione"),
    ("imponibile addizionale", "imponibile_addizionale"),
    ("reddito imponibile", "imponibile"),
    ("imposta netta", "imposta_netta"),
    ("trattamento spettante", "trattamento_spettante"),
    ("addizionale regionale", "add_regionale"),
    ("addizionale comunale", "add_comunale"),
    ("minore o uguale a zero", "complessivo_le0"),
    ("da 0 a 10000", "complessivo_0_10k"),
    ("da 10000 a 15000", "complessivo_10_15k"),
    ("da 15000 a 26000", "complessivo_15_26k"),
    ("da 26000 a 55000", "complessivo_26_55k"),
    ("da 55000 a 75000", "complessivo_55_75k"),
    ("da 75000 a 120000", "complessivo_75_120k"),
    ("oltre 120000", "complessivo_oltre_120k"),
    ("reddito complessivo", "complessivo"),
]


def short_name(col):
    base, _, kind = col.partition(" - ")
    b = " ".join(base.split()).lower()
    name = next(short for key, short in RULES if key in b)
    if not kind:
        return name
    return f"{name}_freq" if kind.strip() == "Frequenza" else f"{name}_euro"


def main():
    mef = pd.read_csv(RAW, sep=";", encoding="latin-1", dtype=str)
    mef = mef.drop(columns=[c for c in mef.columns if c.strip() == ""])

    valid = mef["Codice Istat Comune"].str.fullmatch(r"\d{6}", na=False)
    print("righe scartate (comune mancante/errato):", int((~valid).sum()))
    mef = mef[valid].copy()

    ids = {
        "Anno di imposta": "anno_imposta",
        "Codice Istat Comune": "cod_comune",
        "Codice catastale": "cod_catastale",
    }
    drop_cols = ["Denominazione Comune", "Sigla Provincia", "Regione", "Codice Istat Regione"]
    mef = mef.drop(columns=drop_cols)

    measures = [c for c in mef.columns if c not in ids]
    rename = {c: short_name(c) for c in measures}
    mef = mef.rename(columns={**ids, **rename})

    for c in rename.values():
        mef[c] = pd.to_numeric(mef[c], errors="raise")
    mef["anno_imposta"] = mef["anno_imposta"].astype(int)

    dim = pd.read_parquet(DIM)
    assert set(mef["cod_comune"]) == set(dim["cod_comune"]), "join con dim_comune non pulito"
    assert mef["cod_comune"].is_unique

    OUT.parent.mkdir(parents=True, exist_ok=True)
    mef.to_parquet(OUT, index=False)

    media = mef["complessivo_euro"].sum() / mef["complessivo_freq"].sum()
    print("righe:", len(mef), "colonne:", mef.shape[1])
    print("valori mancanti (privacy) in lavoro_autonomo_freq:", int(mef["lavoro_autonomo_freq"].isna().sum()))
    print("reddito complessivo medio italiano (euro):", round(media))
    print("scritto", OUT)


if __name__ == "__main__":
    main()