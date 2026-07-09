import sqlite3
import pandas as pd

# Buscando os dados do banco
conexao = sqlite3.connect("cotacao_dolar.db")

tabela = pd.read_sql_query("""
    SELECT
        data,
        compra,
        venda,
        media,
        ROUND(venda - compra, 6) AS spread,
        ROUND((media - LAG(media) OVER (ORDER BY data)) / LAG(media) OVER (ORDER BY data) * 100, 4) AS variacao_percentual
    FROM cotacoes
    ORDER BY data
""", conexao)

conexao.close()

# Exportando pra CSV
tabela.to_csv("cotacao_dolar.csv", index=False, sep=";", decimal=",")
print(f"Arquivo exportado com {len(tabela)} linhas!")
print("\nPrimeiras linhas:")
print(tabela.head())
print("\nÚltimas linhas:")
print(tabela.tail())