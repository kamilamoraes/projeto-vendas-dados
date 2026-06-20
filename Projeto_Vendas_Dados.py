import pandas as pd

file_path = 'data/SampleSuperstore.csv'

try:
    df = pd.read_csv(file_path, encoding='latin1')
    df.columns = df.columns.str.strip()

    # --- ETAPA DE LIMPEZA E VERIFICACAO ---
    null_data = df.isnull().sum()
    
    # Verifica se existem linhas duplicadas
    duplicates_count = df.duplicated().sum()
    
    if duplicates_count > 0:
        df = df.drop_duplicates()
    # --------------------------------------

    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()

    sales_by_category = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
    sales_by_region = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)

    print("==========================================")
    print("       RELATORIO EXECUTIVO DE VENDAS      ")
    print("==========================================")
    print(f"Faturamento Total: $ {total_sales:,.2f}")
    print(f"Lucro Total:       $ {total_profit:,.2f}")
    
    print("\nVERIFICACAO DE QUALIDADE DOS DADOS")
    print("-" * 35)
    print(f"Linhas duplicadas removidas: {duplicates_count}")
    print("Valores nulos encontrados por coluna:")
    print(null_data[null_data > 0] if null_data.sum() > 0 else "Nenhum valor nulo encontrado.")

    print("\nRANKING DE VENDAS POR CATEGORIA")
    print("-" * 35)
    print(sales_by_category.apply(lambda x: f"$ {x:,.2f}"))

    print("\nRANKING DE VENDAS POR REGIAO")
    print("-" * 35)
    print(sales_by_region.apply(lambda x: f"$ {x:,.2f}"))
    
    print("\n==========================================")
    print("Processamento concluido com sucesso.")

except FileNotFoundError:
    print("Erro: Arquivo nao encontrado.")
except Exception as e:
    print(f"Erro inesperado: {e}")