import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Buscando os dados do banco
conexao = sqlite3.connect("cotacao_dolar.db")
tabela = pd.read_sql_query("SELECT * FROM cotacoes ORDER BY data", conexao)
conexao.close()

# Convertendo a coluna data de texto pra data de verdade
# (precisamos disso pra o matplotlib entender o eixo X como datas)
tabela["data"] = pd.to_datetime(tabela["data"])

# -----------------------------------------------
# Criando o gráfico com 2 painéis empilhados
# -----------------------------------------------
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
fig.suptitle("Cotação do Dólar (USD/BRL) — Jan a Jul 2026", fontsize=14, fontweight="bold")

# Painel 1: linha da cotação média diária
ax1.plot(tabela["data"], tabela["media"], color="#1F3864", linewidth=1.5, label="Média diária")
ax1.fill_between(tabela["data"], tabela["media"], alpha=0.1, color="#1F3864")
ax1.axhline(y=tabela["media"].mean(), color="red", linestyle="--", linewidth=1, label=f"Média do período: R$ {tabela['media'].mean():.4f}")
ax1.set_ylabel("Cotação (R$)")
ax1.legend(fontsize=9)
ax1.grid(True, alpha=0.3)
ax1.set_title("Evolução da Cotação Média", fontsize=11)
ax1.set_ylim(tabela["media"].min() - 0.05, tabela["media"].max() + 0.05)

# Painel 2: diferença entre compra e venda (spread)
tabela["spread"] = tabela["venda"] - tabela["compra"]
ax2.bar(tabela["data"], tabela["spread"], color="#2E5090", alpha=0.7, label="Spread (venda - compra)")
ax2.set_ylabel("Spread (R$)")
ax2.set_xlabel("Data")
ax2.legend(fontsize=9)
ax2.grid(True, alpha=0.3)
ax2.set_title("Spread Diário (diferença entre compra e venda)", fontsize=11)

# Formatando o eixo X pra mostrar mês/ano
ax1.xaxis.set_major_formatter(mdates.DateFormatter("%b/%Y"))
ax1.xaxis.set_major_locator(mdates.MonthLocator())
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("cotacao_dolar.png", dpi=150)
print("Gráfico salvo como cotacao_dolar.png")