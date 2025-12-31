from matplotlib import pyplot as plt
import seaborn as sns
import numpy as np

# Dados de exemplo (distribuição normal)
dados = np.random.normal(loc=0, scale=1, size=1000)

# Plotando o histograma com Seaborn
sns.histplot(dados, bins=30, kde=True)
plt.xlabel('Valor')
plt.ylabel('Densidade')
plt.title('Histograma com Seaborn')
plt.show()
