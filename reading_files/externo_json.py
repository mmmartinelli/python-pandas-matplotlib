import pandas as pd

# Lendo dados de um arquivo JSON
df_json = pd.read_json('files/data_sample.json')

# Exibindo os primeiros cinco registros do DataFrame
print("Dados do arquivo JSON:")
print(df_json.head())
