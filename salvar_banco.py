import requests
import pandas as pd
import sqlite3
from datetime import datetime

# -----------------------------------------------
# EXTRACT
# -----------------------------------------------
data_inicial = "01-01-2026"
data_final = "07-08-2026"

url = (
    "https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/"
    f"CotacaoDolarPeriodo(dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)"
    f"?@dataInicial='{data_inicial}'&@dataFinalCotacao='{data_final}'&$format=json"
)

resposta = requests.get(url)
dados_brutos = resposta.json()["value"]

# -----------------------------------------------
# TRANSFORM
# -----------------------------------------------
tabela = pd.DataFrame(dados_brutos)

tabela = tabela.rename(columns={
    "cotacaoCompra": "compra",
    "cotacaoVenda": "venda",
    "dataHoraCotacao": "data_hora"
})

tabela["data_hora"] = pd.to_datetime(tabela["data_hora"])
tabela["data"] = tabela["data_hora"].dt.date.astype(str)  # texto pra SQLite entender
tabela["media"] = (tabela["compra"] + tabela["venda"]) / 2
tabela = tabela.drop(columns=["data_hora"])
tabela = tabela[["data", "compra", "venda", "media"]]

# Adicionando coluna de controle: quando esse registro foi inserido
tabela["atualizado_em"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# -----------------------------------------------
# LOAD: salvar no banco SQL
# -----------------------------------------------
conexao = sqlite3.connect("cotacao_dolar.db")

# if_exists="replace" recria a tabela toda vez que rodar
# Isso é útil pra garantir dados sempre atualizados
tabela.to_sql("cotacoes", conexao, if_exists="replace", index=False)

# Verificando o que foi salvo
cursor = conexao.cursor()

# Quantos registros foram salvos?
cursor.execute("SELECT COUNT(*) FROM cotacoes")
total = cursor.fetchone()[0]
print(f"Registros salvos no banco: {total}")

# Qual o período coberto?
cursor.execute("SELECT MIN(data), MAX(data) FROM cotacoes")
periodo = cursor.fetchone()
print(f"Período: de {periodo[0]} até {periodo[1]}")

# Maior e menor cotação do período
cursor.execute("SELECT MAX(venda), MIN(venda) FROM cotacoes")
extremos = cursor.fetchone()
print(f"Maior cotação de venda: R$ {extremos[0]:.4f}")
print(f"Menor cotação de venda: R$ {extremos[1]:.4f}")

# Média geral do período
cursor.execute("SELECT ROUND(AVG(media), 4) FROM cotacoes")
media_geral = cursor.fetchone()[0]
print(f"Média geral do período: R$ {media_geral}")

# Últimas 5 cotações registradas
cursor.execute("SELECT * FROM cotacoes ORDER BY data DESC LIMIT 5")
ultimas = cursor.fetchall()
print("\nÚltimas 5 cotações:")
for linha in ultimas:
    print(f"  {linha[0]} | Compra: {linha[1]} | Venda: {linha[2]} | Média: {linha[3]:.4f}")

conexao.close()
print("\nDados salvos com sucesso em cotacao_dolar.db!")