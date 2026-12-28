SELECT
    cod_uts,
    MIN(nome_uts) AS nome_uts,
    MIN(sigla) AS sigla,
    MIN(cod_regione) AS cod_regione,
    MIN(regione) AS regione,
    COUNT(*) AS n_comuni,
    STRING_AGG(nome_comune, ', ' ORDER BY nome_comune) FILTER (WHERE capoluogo) AS capoluoghi
FROM read_parquet('data/silver/dim_comune.parquet')
GROUP BY cod_uts
ORDER BY cod_uts