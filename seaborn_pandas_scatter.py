from matplotlib import pyplot as plt
import seaborn as sns
import pandas as pd

# Dados de exemplo
dados = pd.DataFrame({'X': [1, 2, 3, 4, 5],
                      'Y': [2, 3, 5, 7, 11]})

# Plotando o gráfico de dispersão com Seaborn
sns.scatterplot(data=dados, x='X', y='Y')

plt.xlabel('X')
plt.ylabel('Y')
plt.title('Gráfico de Dispersão com Seaborn')
plt.show()
