import pandas as pd

def main():
    df = create_dataframe()
    print(df.dtypes)

    show_dataframe(df)
    show_name_column(df)
    show_age_column_bigger_than(df, 30)
    include_sex_in_dataframe(df, ['F', 'M', 'M', 'M'])

    save_dataframe_to_csv(df)

    remove_duplicated_column(df['Sexo'])

    replace_nan_or_none(df)
    remove_nan_or_none(df)

    change_column_type(df, 'Idade', 'int8')

    column_string_to_upper(df, 'Cidade')
    column_string_to_lower(df, 'Nome')


def create_dataframe() -> pd.DataFrame:
    # Criando um DataFrame a partir de um dicionário
    dados = {
        'Nome': ['Alice', 'Bob', 'Charlie', 'David'],
        'Idade': [25, 30, 35, 40],
        'Cidade': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Salvador']
    }
    
    return pd.DataFrame(dados)

def show_dataframe(df):
    # Exibindo o DataFrame
    print("DataFrame original:")
    print(df)
    print()

def show_name_column(df):
    # Selecionando uma coluna
    print("Coluna 'Nome':")
    print(df['Nome'])
    print()

def show_age_column_bigger_than(df, age):
    # Filtrando linhas com base em uma condição
    print("Pessoas com idade superior a 30 anos:")
    print(df[df['Idade'] > age])
    print()

def include_sex_in_dataframe(df, data):
    # Adicionando uma nova coluna
    df['Sexo'] = data
    print("DataFrame com nova coluna 'Sexo':")
    print(df)

def save_dataframe_to_csv(df):
    # Salvando o DataFrame em um arquivo CSV
    df.to_csv('dados.csv', index=False)

def remove_duplicated_column(column_name):
    # Removendo valores duplicados de uma coluna
    print(f"DataFrame sem duplicados na coluna:")
    print(column_name.drop_duplicates())

def replace_nan_or_none(df):
    # Substituindo valores NaN ou None
    print(df.fillna(0))

def remove_nan_or_none(df):
    # Removendo linhas com valores NaN ou None
    print(df.dropna())

def change_column_type(df, column_name, new_type):
    # Alterando o tipo de dados de uma coluna
    df[column_name] = df[column_name].astype(new_type)
    print(df.dtypes)

def column_string_to_upper(df, column_name):
    # Convertendo strings de uma coluna para maiúsculas
    df[column_name] = df[column_name].str.upper()
    print(df)

def column_string_to_lower(df, column_name):
    # Convertendo strings de uma coluna para minúsculas
    df[column_name] = df[column_name].str.lower()
    print(df)


if __name__ == "__main__":
    main()