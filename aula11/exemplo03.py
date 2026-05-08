#pip install sqlalchemy pymysql
from sqlalchemy import create_engine
import pandas as pd

host = 'localhost'
user = 'root'
password = ''
database = 'bd_aula11'

engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}') #criando linha de conexão usado pelo pandas
df = pd.read_sql('tb_produtos', engine)
print(df)