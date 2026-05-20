import pandas as pd

# Importndo os dados csv
df_dados = pd.read_csv('base1.csv', sep=';')
print(df_dados.head())

print('\nMenor preço:')
print(df_dados['preco'].min())

print('\n Maior preço: ')
print(df_dados['preco'].max())

print('\n Média dos preços: ')
print(df_dados['preco'].mean())

print('\n Total dos preços: ')
print(df_dados['preco'].sum())