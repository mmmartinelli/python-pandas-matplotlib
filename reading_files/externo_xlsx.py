import pandas as pd

# Lendo dados de uma planilha do Excel
df_excel = pd.read_excel('files/data_sample.xlsx', sheet_name='Planilha1')

# Exibindo os primeiros cinco registros do DataFrame
print("Dados da planilha do Excel:")
print(df_excel.head())