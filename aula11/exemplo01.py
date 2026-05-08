#pip install pandas
#pip uninstall pandas
import pandas as pd
dados = {
    'cargos': ['assistente', 'auxiliar', 'gerente'],
    'salários': [2500, 1800, 7500]
}
#Every type of variable has its own method which is show when is write a point after the variable
# 'python'.capitalize()
# print('python')
print(dados)
print(type(dados))

# Usando o pandas.
df_dados = pd.DataFrame(dados)
print(df_dados)
print('Printando os cargos')
print(df_dados['cargos'])
print('Printando os salários')
print(df_dados['salários'])

