# pip installe pandas

import pandas as pd

dados = {
    'cargos': ['assistente', 'auxiliar','gerente'],
    'salários':[2500,1000,7500]
}

# 'python.capitalize()

print(dados)
print(type[dados])

# usando o pandas

df_dados = pd.DataFrame(dados)
print('\nPrintando os salários')
print(df_dados['salários'])
print('\nPrintando os cargos')
print(df_dados['cargos'])