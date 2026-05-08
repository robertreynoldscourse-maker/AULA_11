import pandas as pd
dados = {
    'Nome do Filme': ['Avatar', 'Tropa de Elite', 'Lord of the rings'],
    'Ano de lançamento': [2025, 2010, 2015],
    'Gênero': ['Ficção', 'Guerra' , 'Aventura']
}

df_dados = pd.DataFrame(dados)
print(df_dados)
print('\nPrintando os Nomes do Filme')
print(df_dados['Nome do Filme'])
print('\nPrintando o Ano de lançamento')
print(df_dados['Ano de lançamento'])
print('\nPrintano o Gênero')
print(df_dados['Gênero'])