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

