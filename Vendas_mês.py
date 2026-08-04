import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv('Vendas_mês.csv')
print(df)

df.plot(x='Mês', y=['Vendas_Produto_A','Vendas_Produto_B', 'Vendas_Produto_C' ], 
        kind='line',
        marker='o', #adiciona marcadores
        markersize=8, #tamanho dos marcadores
        linewidth=2.5, #espessura das linhas
        title= 'Vendas por Mês',
        grid=True,
        legend=True)
plt.show()