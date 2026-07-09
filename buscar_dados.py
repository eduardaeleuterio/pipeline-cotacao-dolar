import requests
import pandas as pd
from datetime import datetime

# -----------------------------------------------
# EXTRACT: buscar dados da API
# -----------------------------------------------

# Vamos pegar 6 meses de dados históricos reais
data_inicial = "01-01-2026"
data_final = "07-08-2026"

url = (
    "https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/"
    f"CotacaoDolarPeriodo(dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)"
    f"?@dataInicial='{data_inicial}'&@dataFinalCotacao='{data_final}'&$format=json"
)

resposta = requests.get(url)

if resposta.status_code != 200:
    print("Erro ao buscar dados:", resposta.status_code)
    exit()

# A API retorna um dicionário com uma chave 'value'
# que contém a lista de cotações
dados_brutos = resposta.json()["value"]

print(f"Total de registros recebidos: {len(dados_brutos)}")
print("Primeiro registro (exemplo):", dados_brutos[0])

# -----------------------------------------------
# TRANSFORM: limpar e organizar os dados
# -----------------------------------------------

# Transformando a lista de dicionários numa tabela pandas
tabela = pd.DataFrame(dados_brutos)

print("\nColunas originais:", tabela.columns.tolist())
print("\nPrimeiras linhas da tabela:")
print(tabela.head())

# Renomeando colunas pro português/mais claro
tabela = tabela.rename(columns={
    "cotacaoCompra": "compra",
    "cotacaoVenda": "venda",
    "dataHoraCotacao": "data_hora"
})

# A coluna de data vem como texto "2026-07-01 13:11:18.043495"
# Precisamos converter pro tipo "data" de verdade
tabela["data_hora"] = pd.to_datetime(tabela["data_hora"])

# Criando uma coluna só com a data (sem hora) — mais útil pra análise
tabela["data"] = tabela["data_hora"].dt.date

# Criando uma coluna de média entre compra e venda
tabela["media"] = (tabela["compra"] + tabela["venda"]) / 2

# Removendo a coluna de data_hora completa (já temos a data separada)
tabela = tabela.drop(columns=["data_hora"])

# Reordenando as colunas
tabela = tabela[["data", "compra", "venda", "media"]]

print("\nTabela tratada:")
print(tabela.head(10))
print(f"\nTotal de dias: {len(tabela)}")