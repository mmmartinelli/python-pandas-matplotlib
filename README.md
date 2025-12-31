# Análise de dados com python

## Por que utilizar Python para manipular e analisar dados

No geral, Python é uma escolha popular para manipulação e análise de dados devido à sua facilidade de uso, versatilidade e eficiência. Ele nos permite focar mais na análise e menos na implementação técnica, resultando em uma experiência mais produtiva e agradável.

### Simplicidade e Legibilidade

Python é conhecido por sua sintaxe simples e legibilidade, o que torna mais fácil escrever e entender código, especialmente para iniciantes. Isso se traduz em maior produtividade e menos tempo gasto na resolução de problemas de sintaxe.

### Vasta Biblioteca de Ferramentas

Python possui uma vasta coleção de bibliotecas especializadas em análise de dados, como Pandas, NumPy e Matplotlib. Essas bibliotecas oferecem funcionalidades poderosas para manipular, processar e visualizar dados de forma eficiente.

### Comunidade Ativa:

Python tem uma comunidade ativa de desenvolvedores que contribuem com bibliotecas e recursos. Isso significa acesso a uma rica fonte de documentação, tutoriais e suporte online.

### Integração e Interoperabilidade

Python pode ser facilmente integrado com outras linguagens e ferramentas, permitindo a construção de sistemas mais complexos e a utilização de diferentes tecnologias em conjunto.

### Grande Ecossistema

Além das bibliotecas específicas para análise de dados, Python é amplamente utilizado em muitas áreas, incluindo desenvolvimento web, automação, inteligência artificial e aprendizado de máquina. Isso significa que as habilidades em Python são úteis em diversos contextos profissionais.

### Ferramentas de Visualização

Python oferece ferramentas poderosas para visualização de dados, como Matplotlib, Seaborn e Plotly. Essas ferramentas permitem criar gráficos e visualizações interativas de forma eficiente.

## Principais bibliotecas do Python

### Pandas

Pandas é uma biblioteca popular de análise de dados em Python que oferece estruturas flexíveis e eficientes para manipular dados tabulares. O principal objeto do pandas é o DataFrame, uma estrutura bidimensional semelhante a uma tabela, ideal para armazenar e manipular dados de forma intuitiva. Com o pandas, os usuários podem realizar facilmente operações de limpeza, transformação e análise estatística em conjuntos de dados, facilitando a exploração e preparação dos dados para análises mais avançadas.

Além do DataFrame, o pandas fornece a estrutura de dados Series, uma matriz unidimensional que permite armazenar e manipular diferentes tipos de dados. Pandas simplifica tarefas comuns de manipulação de dados, como indexação poderosa, operações de agrupamento e agregação, tratamento de dados ausentes e integração com outras bibliotecas de análise de dados, como NumPy e Matplotlib. Com seu suporte abrangente para entrada/saída de dados em vários formatos, o pandas é amplamente utilizado em ciência de dados, análise financeira, desenvolvimento web e outras áreas onde a manipulação eficiente de dados é essencial.

![DataFrame Pandas](images/pandas.png)

### Numpy

NumPy é uma biblioteca fundamental em Python para computação numérica que oferece suporte para arrays multidimensionais e operações matemáticas eficientes. O principal objeto em NumPy é o ndarray (N-dimensional array), que permite armazenar e manipular dados de forma eficiente, fornecendo operações vetorizadas rápidas para realizar cálculos complexos em grandes conjuntos de dados. Com o NumPy, os usuários podem realizar operações matemáticas avançadas, como álgebra linear, transformações Fourier e manipulação de dados numéricos com facilidade e eficiência.

Além de suas capacidades de array multidimensional, o NumPy também oferece funcionalidades úteis para geração de números aleatórios, integração com código em C/C++ e interoperabilidade com outras bibliotecas importantes em Python, como Pandas e Matplotlib. O uso extensivo do NumPy em áreas como ciência de dados, aprendizado de máquina, processamento de sinais e simulações numéricas reflete sua importância como uma base essencial para muitas outras bibliotecas e aplicações de alto desempenho em Python.

### Matplotlib

Matplotlib é uma biblioteca amplamente utilizada em Python para criação de visualizações e gráficos de alta qualidade. Com Matplotlib, os usuários podem gerar uma variedade de tipos de gráficos, incluindo gráficos de linha, dispersão, barras, histogramas, contornos, entre outros. A biblioteca oferece controle detalhado sobre cada aspecto dos gráficos, permitindo personalização completa de cores, estilos, rótulos, legendas e outros elementos visuais.

A Matplotlib é flexível e pode ser utilizada de várias maneiras: diretamente a partir do console Python, integrada em notebooks Jupyter ou incorporada em aplicativos web através de frameworks como Flask ou Django. Além disso, Matplotlib é compatível com diferentes ambientes de exibição, permitindo a exportação de gráficos em vários formatos, como PNG, PDF, SVG, e incorporação em interfaces gráficas de usuário (GUIs). Essa versatilidade e poder tornam a Matplotlib uma escolha essencial para visualização de dados em diversas áreas, incluindo ciência de dados, pesquisa acadêmica, engenharia e análise financeira.

![Chart Matplotlib](images/matplotlib.png)

## Trabalhando com o Pandas

O Pandas é uma biblioteca de código aberto amplamente utilizada em Python para manipulação e análise de dados. Ela oferece estruturas de dados flexíveis e poderosas, projetadas para tornar a análise de dados rápida e fácil em Python. Algumas das principais funcionalidades do Pandas incluem:

### Estruturas de Dados

O Pandas fornece duas principais estruturas de dados: Series e DataFrame.

#### Series

É uma estrutura unidimensional que pode conter qualquer tipo de dados, como números inteiros, números de ponto flutuante, strings, etc.

#### DataFrame

É uma estrutura de dados bidimensional semelhante a uma tabela de banco de dados ou uma planilha do Excel. Consiste em linhas e colunas, onde cada coluna pode ter um tipo de dados diferente.

![DataFrame](images/dataframe.png)

### Manipulação de Dados

O Pandas oferece um conjunto de funções poderosas para manipular e transformar dados, incluindo:

- Seleção, indexação e filtragem de dados.
- Adição, remoção e renomeação de colunas.
- Tratamento de valores ausentes (NaN).
- Operações de agrupamento e agregação.
- Ordenação de dados.
- Fusão e concatenação de DataFrames.

Entrada e Saída de Dados: O Pandas suporta uma variedade de formatos de arquivos para entrada e saída de dados, incluindo:

- CSV (Comma-Separated Values)
- Excel
- SQL
- JSON (JavaScript Object Notation)
- HDF5 (Hierarchical Data Format version 5)
- E muitos outros.

### Visualização de Dados

Embora o Pandas não seja uma biblioteca de visualização de dados em si, ele é frequentemente usado em conjunto com bibliotecas de visualização, como Matplotlib e Seaborn, para criar gráficos e visualizações a partir dos dados.

### Manipulação de Séries Temporais

O Pandas possui funcionalidades específicas para lidar com séries temporais, como indexação de datas, resampling (reamostragem), shifting (deslocamento) e rolling (média móvel).

## Como utilizar o Pandas?

Para começar a utilizar o Pandas, primeiro você precisa instalar a biblioteca. Se você ainda não tiver o Pandas instalado, pode fazê-lo usando o pip, o gerenciador de pacotes do Python. Basta abrir o terminal ou prompt de comando e digitar:

```bash
pip install pandas
```

Crie um arquivo `.py`, copie e cole o código abaixo:

```python
import pandas as pd

# Criando um DataFrame a partir de um dicionário
dados = {
    'Nome': ['Alice', 'Bob', 'Charlie', 'David'],
    'Idade': [25, 30, 35, 40],
    'Cidade': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Salvador']
}

df = pd.DataFrame(dados)

# Exibindo o DataFrame
print("DataFrame original:")
print(df)
print()

# Selecionando uma coluna
print("Coluna 'Nome':")
print(df['Nome'])
print()

# Filtrando linhas com base em uma condição
print("Pessoas com idade superior a 30 anos:")
print(df[df['Idade'] > 30])
print()

# Adicionando uma nova coluna
df['Sexo'] = ['F', 'M', 'M', 'M']
print("DataFrame com nova coluna 'Sexo':")
print(df)
```

Resultado da execução:

```bash
DataFrame original:
      Nome  Idade          Cidade
0    Alice     25       São Paulo
1      Bob     30  Rio de Janeiro
2  Charlie     35  Belo Horizonte
3    David     40        Salvador

Coluna 'Nome':
0      Alice
1        Bob
2    Charlie
3      David
Name: Nome, dtype: object

Pessoas com idade superior a 30 anos:
      Nome  Idade          Cidade
2  Charlie     35  Belo Horizonte
3    David     40        Salvador

DataFrame com nova coluna 'Sexo':
      Nome  Idade          Cidade Sexo
0    Alice     25       São Paulo    F
1      Bob     30  Rio de Janeiro    M
2  Charlie     35  Belo Horizonte    M
3    David     40        Salvador    M
```

### Leitura de dados em diferentes formatos

O Pandas oferece várias funções para ler dados de diferentes fontes e formatos de arquivo, tornando a leitura e manipulação de dados muito fácil e eficiente. Vamos conhecer os formatos mais comuns e como você pode ler dados deles usando o Pandas:

#### CSV (Comma-Separated Values)

Para ler dados de um arquivo CSV, você pode usar a função `pd.read_csv()`:

```python
import pandas as pd

# Lendo dados de um arquivo CSV
df_csv = pd.read_csv('dados.csv')

# Exibindo os primeiros cinco registros do DataFrame
print("Dados do arquivo CSV:")
print(df_csv.head())
```

#### Excel

Para ler dados de um arquivo do Excel, você pode usar a função `pd.read_excel()`:

```python
import pandas as pd

# Lendo dados de uma planilha do Excel
df_excel = pd.read_excel('dados.xlsx', sheet_name='Planilha1')

# Exibindo os primeiros cinco registros do DataFrame
print("Dados da planilha do Excel:")
print(df_excel.head())
```

#### JSON (JavaScript Object Notation):

Para ler dados de um arquivo JSON, você pode usar a função `pd.read_json()`:

```python
import pandas as pd

# Lendo dados de um arquivo JSON
df_json = pd.read_json('dados.json')

# Exibindo os primeiros cinco registros do DataFrame
print("Dados do arquivo JSON:")
print(df_json.head())
```

### Salvando dados em arquvios

Nós também podemos fazer o caminho inverso, ou seja, transformar um arquivo em csv, por exemplo, e salvá-lo:

```python
# Criando um DataFrame de exemplo
dados = {'Nome': ['Alice', 'Bob', 'Charlie'],
         'Idade': [25, 30, 35],
         'Cidade': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte']}
df = pd.DataFrame(dados)

# Salvando o DataFrame em um arquivo CSV
df.to_csv('dados.csv', index=False)
```

## Análise exploratória de dados

### Estatísticas descritivas e resumo de dados

Entender a distribuição e as estatísticas descritivas dos dados é uma etapa crucial na análise exploratória de dados. O Pandas oferece uma variedade de métodos para calcular estatísticas descritivas e resumir os dados. Vamos tomar contato com algumas técnicas:

#### Descrição Estatística Básica

Use o método `describe()` para obter estatísticas descritivas básicas para todas as colunas numéricas em um DataFrame.

Exemplo:

```python
import pandas as pd

# Criando um DataFrame de exemplo
dados = {'Idade': [25, 30, 35, 40, 45],
         'Altura': [160, 175, 180, 165, 170],
         'Peso': [65, 70, 75, 80, 85]}
df = pd.DataFrame(dados)

# Calculando estatísticas descritivas básicas
descricao = df.describe()
print(descricao)
```

Resultado:

```bash
Comando   Idade      Altura       Peso
count   5.000000    5.000000   5.000000
mean   35.000000  170.000000  75.000000
std     7.905694    7.905694   7.905694
min    25.000000  160.000000  65.000000
25%    30.000000  165.000000  70.000000
50%    35.000000  170.000000  75.000000
75%    40.000000  175.000000  80.000000
max    45.000000  180.000000  85.000000
```

#### Contagem de Valores Únicos

Use o método `value_counts()` para contar os valores únicos em uma coluna.

Exemplo:

```python
# Contando os valores únicos na coluna 'Idade'
contagem_idade = df['Idade'].value_counts()
print(contagem_idade)
```

Resultado:

```bash
Idade
25    1
30    1
35    1
40    1
45    1
Name: count, dtype: int64
```

#### Correlação entre Variáveis

Use o método `corr()` para calcular a correlação entre as variáveis em um DataFrame.

Exemplo:

```python
# Calculando a correlação entre as variáveis
correlacao = df.corr()
print(correlacao)
```

Resultado:

```bash
        Idade  Altura  Peso
Idade     1.0     0.2   1.0
Altura    0.2     1.0   0.2
Peso      1.0     0.2   1.0
```

#### Agrupamento e Resumo

Use o método `groupby()` para agrupar os dados por uma ou mais colunas e calcular estatísticas resumidas para cada grupo.

Exemplo:

```python
# Calculando a média da idade para cada grupo de altura
resumo = df.groupby('Altura')['Idade'].mean()
print(resumo)
```

Resultado:

```bash
Altura
160    25.0
165    40.0
170    45.0
175    30.0
180    35.0
Name: Idade, dtype: float64
```

## Visualização de dados

A visualização de dados é uma parte essencial da análise exploratória, permitindo entender melhor a distribuição e os padrões nos dados. Vamos conhecer duas bibliotecas que nos ajudarão nesse processo: **Matplotlib** e **Seaborn**.

### Matplotlib

#### Gráfico de Dispersão com Matplotlib

O gráfico de dispersão é útil para visualizar a relação entre duas variáveis contínuas.
Exemplo com Matplotlib:

```python
import matplotlib.pyplot as plt

# Dados de exemplo
x = [1, 2, 3, 4, 5]
y = [2, 3, 5, 7, 11]

# Plotando o gráfico de dispersão
plt.scatter(x, y)
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Gráfico de Dispersão')
plt.show()
```

Resultado:

![Matplotlib - Gráfico de dispersão](images/matplotlib_scatter.png)

#### Histograma com Matplotlib

O histograma é usado para visualizar a distribuição de uma variável contínua.
Exemplo com Matplotlib:

```python
import matplotlib.pyplot as plt

# Dados de exemplo
dados = [1, 1.5, 2, 2.5, 3, 3.5, 3.5, 4, 4.5, 5, 5.5, 6, 6.5, 7]

# Plotando o histograma
plt.hist(dados, bins=5, color='skyblue', edgecolor='black')

# Adicionando rótulos e título
plt.xlabel('Valor')
plt.ylabel('Frequência')
plt.title('Histograma de Dados de Exemplo')

# Exibindo o histograma
plt.show()
```

`bins=5` é um parâmetro que define o número de intervalos em que os dados serão divididos no histograma. Os "bins" (ou intervalos) representam as barras verticais no histograma, e cada barra contém a contagem de observações que caem dentro desse intervalo.

Especificamente, o parâmetro `bins=5` indica que queremos dividir os dados em 5 intervalos ou bins. Isso significa que o histograma terá 5 barras, cada uma representando a frequência de observações dentro de um intervalo específico.

Se não especificarmos o número de bins, o Matplotlib tentará escolher automaticamente um valor adequado com base nos dados fornecidos. No entanto, é comum ajustar manualmente o número de bins para melhor visualização dos dados, dependendo da distribuição e do número de observações disponíveis.

Resultado:

![Matplotlib - Gráfico de Histograma](images/matplotlib_hist.png)

## Identificação de padrões e tendências

Identificar padrões e tendências relevantes nos dados é uma etapa importante na análise exploratória de dados. Isso envolve a aplicação de técnicas estatísticas e de visualização para entender melhor a estrutura subjacente dos dados e extrair insights significativos. Alguns exemplos são:

### Análise Descritiva

Comece com uma análise descritiva básica dos dados, calculando estatísticas resumidas como média, mediana, moda, desvio padrão, percentis, etc. Isso ajuda a entender a distribuição central, dispersão e forma dos dados.

### Visualização

Use visualizações como gráficos de linha, gráficos de dispersão, histogramas, boxplots, etc., para identificar padrões e tendências nos dados. Por exemplo, uma tendência crescente ou decrescente em um gráfico de linha pode indicar uma mudança ao longo do tempo, enquanto agrupamentos em um gráfico de dispersão podem indicar clusters de dados relacionados.

### Modelagem Estatística

Aplique técnicas estatísticas e modelagem para identificar padrões mais complexos nos dados. Isso pode incluir análise de séries temporais, regressão para modelar relacionamentos entre variáveis, clustering para identificar grupos de dados semelhantes, etc.

### Análise de Séries Temporais

Se os dados forem relacionados ao tempo, como vendas ao longo do tempo, use técnicas de análise de séries temporais para identificar padrões sazonais, tendências de longo prazo, ciclos e flutuações irregulares nos dados.

### Análise de Cluster

Aplique técnicas de clusterização, como k-means, DBSCAN, ou hierarchical clustering, para identificar grupos de dados semelhantes. Isso pode revelar padrões intrínsecos nos dados e ajudar na segmentação de clientes, identificação de perfis de usuários, etc.

### Análise de Associação

Use técnicas como regras de associação (por exemplo, algoritmo Apriori) para identificar padrões de associação entre diferentes variáveis nos dados. Isso pode revelar relações interessantes entre itens em conjuntos de dados transacionais, como cestas de compras.

### Aprendizado de Máquina

Aplique algoritmos de aprendizado de máquina para descobrir padrões complexos e relacionamentos nos dados. Isso pode incluir algoritmos de classificação, regressão, agrupamento, redução de dimensionalidade, entre outros.

---

Ao combinar essas abordagens, você pode identificar padrões e tendências relevantes nos seus dados, o que pode levar a insights valiosos e orientar decisões informadas. Vamos analisar alguns exemplos:

#### Análise Descritiva dos dados

Exemplo: Calcular média, mediana e desvio padrão de uma variável numérica.

```python
import pandas as pd

# DataFrame de exemplo
dados = {'Idade': [25, 30, 35, 40, 45]}
df = pd.DataFrame(dados)

# Estatísticas descritivas básicas
media = df['Idade'].mean()
mediana = df['Idade'].median()
desvio_padrao = df['Idade'].std()

print(f'Média: {media}, Mediana: {mediana}, Desvio Padrão: {desvio_padrao}')
```

Resultado:

```bash
Média: 35.0, Mediana: 35.0, Desvio Padrão: 7.905694150420948
```

#### Visualização dos dados

Exemplo: Plotar um gráfico de linha para visualizar a tendência ao longo do tempo.

```python
import matplotlib.pyplot as plt

# Dados de exemplo (vendas ao longo de 5 anos)
anos = [2016, 2017, 2018, 2019, 2020]
vendas = [100, 120, 150, 180, 200]

# Plotar o gráfico de linha
plt.plot(anos, vendas, marker='o')
plt.xlabel('Ano')
plt.ylabel('Vendas')
plt.title('Vendas ao Longo do Tempo')
plt.show()
```

Resultado:

![Matplotlib - Sales example](images/matplotlib_sales_example.png)

## Identificação e tratamento de valores ausentes

Identificar e lidar com valores ausentes é uma etapa crítica na preparação e análise de dados, pois valores ausentes podem prejudicar a precisão das análises e modelos.

### Identificação de Valores Ausentes

Use métodos como `isnull()` e `info()` para identificar valores ausentes em um DataFrame.

Exemplo:

```python
import pandas as pd

# Carregar dados com valores ausentes
df = pd.read_csv('dados.csv')

# Verificar se há valores ausentes em cada coluna
print(df.isnull().sum())

# Visualizar informações sobre o DataFrame
print(df.info())
```

### Tratamento de Valores Ausentes

```python
import pandas as pd
import numpy as np

# Criar um DataFrame de exemplo com valores ausentes
dados = {
    'Id': [1, 2, 3, 4, 5],
    'Nome': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Idade': [25, 30, np.nan, 40, 45],
    'Altura': [160, np.nan, 180, 165, np.nan]
}

df = pd.DataFrame(dados)

# Salvar o DataFrame como um arquivo CSV
print(df)
df.to_csv('dados.csv', index=False)
```

Existem várias abordagens para tratar valores ausentes, incluindo remoção, imputação, e interpolação.

#### Remoção de Linhas ou Colunas

Use `dropna()` para remover linhas ou colunas com valores ausentes.
Exemplo:

```python
# Remover linhas com valores ausentes em qualquer coluna
df_limpo = df.dropna()

# Remover colunas com valores ausentes
df_limpo = df.dropna(axis=1)
```

#### Imputação de Valores

Preencha os valores ausentes com uma estimativa, como a média, mediana ou moda.
Exemplo:

```python
# Preencher valores ausentes com a média da coluna
media = df['Idade'].mean()
df['Idade'] = df['Idade'].fillna(media)
```

#### Interpolação

Estime valores ausentes com base em valores próximos usando interpolação linear ou outras técnicas de interpolação.
Exemplo:

```python
# Interpolar valores ausentes na coluna 'Altura'
df['Altura'] = df['Altura'].interpolate()
```

## Visualizações

### Gráfico de Barras

Um gráfico de barras para visualizar a contagem de categorias em uma variável categórica.

```python
import matplotlib.pyplot as plt

# Dados fictícios
categorias = ['A', 'B', 'C', 'D', 'E']
contagem = [20, 35, 30, 25, 40]

# Plotar o gráfico de barras
plt.bar(categorias, contagem, color='skyblue')
plt.xlabel('Categoria')
plt.ylabel('Contagem')
plt.title('Contagem por Categoria')
plt.show()
```

Resultado:

![Matplotlib - Bars](images/matplotlib_bars.png)

### Gráfico de Dispersão

um gráfico de dispersão para visualizar a relação entre duas variáveis numéricas.

```python
import matplotlib.pyplot as plt
import numpy as np

# Dados fictícios
x = np.random.randn(100)
y = 2 * x + np.random.randn(100)

# Plotar o gráfico de dispersão
plt.scatter(x, y, color='orange')
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Gráfico de Dispersão')
plt.show()
```

Resultado:

![Matplotlib - Scatter](images/matplotlib_scatter_2.png)

### Histograma com KDE usando Seaborn

Um histograma com uma estimativa da densidade de probabilidade kernel (KDE) usando Seaborn.

```python
import seaborn as sns
import numpy as np

# Dados fictícios (distribuição normal)
dados = np.random.normal(loc=0, scale=1, size=1000)

# Plotar o histograma com KDE
sns.histplot(dados, bins=30, kde=True, color='green')
plt.xlabel('Valor')
plt.ylabel('Densidade')
plt.title('Histograma com KDE')
plt.show()
```

Resultado:

![Seaborn - Histplot](images/seaborn_histplot.png)

### Gráfico de Pizza

Um gráfico de pizza para mostrar a distribuição das categorias em um conjunto de dados.

```python
import matplotlib.pyplot as plt

# Dados fictícios
categorias = ['A', 'B', 'C', 'D', 'E']
contagem = [20, 35, 30, 25, 40]

# Plotar o gráfico de pizza
plt.pie(contagem, labels=categorias, autopct='%1.1f%%', startangle=140)
plt.axis('equal')  # Para garantir que o gráfico de pizza seja desenhado como um círculo
plt.title('Distribuição de Categorias')
plt.show()
```

Resultado:

![Matplotlib - Pie](images/matplotlib_pie.png)

### Gráfico de Caixa (Boxplot)

Um gráfico de caixa para visualizar a distribuição e os valores atípicos em um conjunto de dados.

```python
import seaborn as sns

# Dados fictícios
dados = sns.load_dataset('iris')

# Plotar o gráfico de caixa
sns.boxplot(x='species', y='petal_length', data=dados)
plt.xlabel('Espécie')
plt.ylabel('Comprimento da Pétala')
plt.title('Gráfico de Caixa')
plt.show()
```

Resultado:

![Seaborn - Boxplot](images/seaborn_boxplot.png)