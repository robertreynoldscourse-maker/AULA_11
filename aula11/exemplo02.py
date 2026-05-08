import pandas as pd

#Importando os dados csv
df_dados = pd.read_csv('./aula11/base1.csv', sep=';')
print(df_dados.head())
print(df_dados['produto'].max()) #Devolve o inicio do string mais próximo de Z
print(df_dados['preco'].max()) #Devolve o maior valor numérico
print(df_dados['vendidos'].max()) #Devolve o maior valor numérico
print()
print('\nO Menor preco')
print(df_dados['preco'].min())
print('\nO Maior preco')
print(df_dados['preco'].max())
print('\nA media dos preços')
print(df_dados['preco'].mean())
print('\nA soma dos preços')
print(df_dados['preco'].sum())
print('\nA desviação padrão dos preços')
print(df_dados['preco'].std())
print('\nA variância dos preços')
print(df_dados['preco'].var())
print('\nA moda dos preços')
print(df_dados['preco'].mode())
print('\nO número de células preenchidas')
print(df_dados['preco'].count())
print('\nBota todos as medias')
print(df_dados['preco'].describe())