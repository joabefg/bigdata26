# 1. importação das bibliotecas
import pandas as pd

# 2. importar os arquivos
df_amz = pd.read_csv("amazon_produtos.csv")
df_shp = pd.read_json("shopee_produtos.json")
df_ml = pd.read_excel("mercado_livre_produtos.xlsx")

# 3. padronizar as colunas
df_amz = df_amz.rename(columns={
    "product_name":"produto",
    "category": "categoria",
    "price": "preco",
    "rating": "avaliacao",
    "units_sold": "vendas"
})
df_shp = df_shp.rename(columns={
    "item":"produto",
    "cat": "categoria",
    "valor": "preco",
    "nota": "avaliacao",
    "vendas": "vendas"
})
df_ml = df_ml.rename(columns={
    "nome_produto":"produto",
    "categoria": "categoria",
    "preco": "preco",
    "avaliacao": "avaliacao",
    "unidades_vendidas": "vendas"
})

"""
# 4. Juntar os três datasets em um
df_vendas = df_amz.merge(df_shp, how = 'outer')
df_vendas = df_vendas.merge(df_ml, how = 'outer')
print(df_vendas.columns)
"""
df_vendas = pd.concat([df_amz, df_shp, df_ml], axis=0, ignore_index=True)


# 5. converter as colunas decimais para decimal
df_vendas['preco'] = df_vendas['preco'].astype(str).str.replace(',','.', regex=False)
df_vendas['preco'] = pd.to_numeric(df_vendas['preco'],errors='coerce')

# 6. tirar pontos e vírgulas dos campos inteiros
df_vendas['vendas'] = df_vendas['preco'].astype(str).str.replace(',','', regex=False)

# Hoje
# 7. Validar campos de texto.
# 8. Validar campos decimais.
# 9. Validar campos inteiros. 