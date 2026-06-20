import pandas as pd
from sqlalchemy import create_engine

# Preparacao do ambiente
file_path = 'data/SampleSuperstore.csv'
df = pd.read_csv(file_path, encoding='latin1')

# Limpeza automatica: tira espacos e coloca tudo em minusculo
df.columns = [c.strip().lower().replace(' ', '_').replace('-', '_') for c in df.columns]

# Criacao do banco de dados em memoria
engine = create_engine('sqlite://')
df.to_sql('vendas', con=engine, index=False)

def executar_consulta(titulo, query):
    print(f"\n--- {titulo} ---")
    try:
        resultado = pd.read_sql(query, con=engine)
        print(resultado)
    except Exception as e:
        print(f"Erro na consulta: {e}")
    print("-" * 30)

# --- CONSULTAS SQL ---

# 1. Filtro Simples (Usa colunas que sabemos que existem)
query_filtro = "SELECT segment, region, sales FROM vendas LIMIT 5"
executar_consulta("AMOSTRA DE DADOS (SQL)", query_filtro)

# 2. Faturamento por Segmento
query_segmento = """
SELECT segment, SUM(sales) as faturamento_total
FROM vendas 
GROUP BY segment
ORDER BY faturamento_total DESC
"""
executar_consulta("FATURAMENTO POR SEGMENTO", query_segmento)

# 3. Faturamento Total e Lucro Total
query_resumo = """
SELECT 
    SUM(sales) as faturamento_total,
    SUM(profit) as lucro_total,
    AVG(discount) * 100 as desconto_medio_percentual
FROM vendas
"""
executar_consulta("RESUMO FINANCEIRO DA OPERAÇÃO (SQL)", query_resumo)

# 4. Top 5 Estados com Maior Volume de Vendas (Substituiu os Clientes com sucesso!)
query_top_estados = """
SELECT 
    state as estado,
    COUNT(quantity) as total_itens_vendidos,
    SUM(sales) as total_faturado
FROM vendas
GROUP BY state
ORDER BY total_faturado DESC
LIMIT 5
"""
executar_consulta("TOP 5 ESTADOS COMPRADORES (SQL)", query_top_estados)

# 5. Ranking de Vendas e Lucro por Categoria de Produto
query_categorias = """
SELECT 
    category as categoria,
    SUM(sales) as vendas_totais,
    SUM(profit) as lucro_total
FROM vendas
GROUP BY category
ORDER BY vendas_totais DESC
"""
executar_consulta("DESEMPENHO POR CATEGORIA DE PRODUTO (SQL)", query_categorias)