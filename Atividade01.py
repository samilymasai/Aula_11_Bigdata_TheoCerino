# 3 filmes ano genero 
import pandas as pd
dados = { 
    'nomes': ['Carros','titanic','corra'],
    'lançamento':[2006,1997,2017],
    'genero' : ['romance epico','ação','terror'],
}



df_dados = pd.DataFrame(dados)

print('\nOs filmes ')
print(df_dados['nomes'])
print('\nOs anos de lançamento')
print(df_dados['lançamento'])
print('\nOs gêneros')
print(df_dados['genero'])

