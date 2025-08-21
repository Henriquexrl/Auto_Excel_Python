
import pandas as pd

# importar base de dados
tabela_vendas = pd.read_excel('Vendas.xlsx')



# visualizar dados
pd.set_option('display.max_columns', None)
print(tabela_vendas)

# faturamento por loja
faturamento = tabela_vendas[['ID Loja', 'Valor Final']].groupby('ID Loja').sum()
print(faturamento)
# quantidade de produtos vendidos por loja
quantidade = tabela_vendas[['ID Loja', 'Quantidade']].groupby('ID Loja').sum()
print(quantidade)

# ticket médio por produto em cada loja
ticket_medio = faturamento['Valor Final'] / quantidade['Quantidade']
print(ticket_medio)






