import pandas as pd

# Lendo dados de um arquivo CSV
df_csv = pd.read_csv('files/data_sample.csv')

# Exibindo os primeiros cinco registros do DataFrame
print("Dados do arquivo CSV:")
print(df_csv.head())