import pandas as pd
import matplotlib.pyplot as plt

#Cria um Data Frame de Exemplo

# dados = {
#     'Ano':[ 2019,2020,2021,2022,2023],
#     'Vendas':[150,200,250,300,350]
# }

# df = pd.DataFrame(dados)
# df.to_csv('Vendas.csv', index=False)#Salva o data frame em um arquivo CSV sem
df = pd.read_csv('Vendas.csv')#Lê o arquivo CSV e crua um novo data frame
#Cria o Gráfico de Linha(padrão)

df.plot(x='Ano', y='Vendas', title= 'Vebdas por Ano')
plt.show()