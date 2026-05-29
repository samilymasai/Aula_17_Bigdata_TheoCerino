from sqlalchemy import create_engine
import pandas as pd 

host = 'localhost'
user = 'root'
password = ''
database = 'gestão-comercial'

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)



df_clientes = pd.read_sql('tb_clientes', engine)
df_itens = pd.read_sql('tb_itens', engine)
df_pedidos = pd.read_sql('tb_pedidos', engine)
df_produtos = pd.read_sql('tb_produtos', engine)

df_merge1 = pd.merge(df_itens, df_produtos, on='codigo_produto')
df_merge2 = pd.merge(df_merge1, df_pedidos, on='codigo_pedido')
df_final = pd.merge(df_merge2, df_clientes, on='codigo_cliente')

print(
        df_final[[
            'nome', 'sobrenome',
            'cidade', 'codigo_pedido', 'data_pedido', 'produto',
            'valor'
        ]]
    )
# print(df_final)

#nome do cliente;  

#sobrenome;  

#cidade 

#código do pedido;  

#data do pedido;  

#produto comprado;  

#valor do pedido.  

 