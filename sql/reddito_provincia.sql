SELECT
    d.sigla,
    d.nome_uts AS provincia,
    d.regione,
    COUNT(*) AS n_comuni,
    SUM(f.contribuenti) AS contribuenti,
    ROUND(
        SUM(f.complessivo_euro) FILTER (WHERE f.complessivo_euro IS NOT NULL AND f.complessivo_freq IS NOT NULL)
        / SUM(f.complessivo_freq) FILTER (WHERE f.complessivo_euro IS NOT NULL AND f.complessivo_freq IS NOT NULL)
    ) AS reddito_medio
FROM fact_reddito_comune AS f
JOIN dim_comune AS d USING (cod_comune)
GROUP BY d.sigla, d.nome_uts, d.regione
ORDER BY reddito_medio DESC;