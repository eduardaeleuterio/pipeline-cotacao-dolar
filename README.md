# Pipeline ETL — Cotação do Dólar (USD/BRL)

## Sobre o projeto
Pipeline de dados automatizado que extrai cotações reais do dólar da API pública do 
Banco Central do Brasil (PTAX), transforma e limpa os dados com Python e pandas, 
armazena num banco de dados relacional (SQLite) e visualiza os resultados via 
matplotlib e Power BI.

## Tecnologias utilizadas
- Python (requests, pandas, matplotlib, sqlite3)
- SQL (SQLite) com Window Functions (LAG)
- Power BI Desktop
- API pública do Banco Central do Brasil (PTAX)

## Arquitetura do pipeline (ETL)
**Extract:** coleta automática de dados via API REST do BACEN  
**Transform:** limpeza, formatação de datas, cálculo de spread e variação percentual  
**Load:** armazenamento em banco SQLite + exportação CSV para Power BI  

## Dashboard
O dashboard no Power BI apresenta:
- Cotação média, máxima e mínima do período (Jan–Jul 2026)
- Evolução diária da cotação (gráfico de linha)
- Variação percentual dia a dia (gráfico de barras)

## Principais insights
- O dólar atingiu seu pico em Janeiro/2026 (R$ 5,44) e mínimo em Maio/2026 (R$ 4,90)
- Variação total de R$ 0,54 no período — impacto significativo para empresas importadoras/exportadoras
- O spread PTAX se manteve consistente em R$ 0,0006 na maioria dos dias

## Como rodar
```bash
pip install requests pandas matplotlib
python buscar_dados.py
python salvar_banco.py
python grafico_cotacao.py
python exportar_csv.py
```

## Aprendizados
Neste projeto aprendi a consumir uma API REST real (do Banco Central do Brasil) usando 
Python, entendendo como fazer requisições HTTP e tratar a resposta em formato JSON. 
Pratiquei o conceito de pipeline ETL completo — desde a extração automática dos dados 
até o armazenamento em banco SQL e a visualização final no Power BI. Também utilizei 
Window Functions no SQL (função LAG) para calcular variação percentual diária, um 
recurso avançado muito valorizado em análise de dados. No Power BI, aprendi a importar 
dados, criar visuais interativos e montar um dashboard executivo com KPIs, gráfico de 
linha e gráfico de barras.
