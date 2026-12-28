SELECT
    cod_uts,
    COUNT(*) AS n_comuni,
    MAX(CASE WHEN capoluogo THEN nome_comune END) AS capoluogo
FROM read_parquet('data/silver/dim_comune.parquet')
GROUP BY cod_uts, cod_provincia, cod_regione, regione
ORDER BY cod_uts