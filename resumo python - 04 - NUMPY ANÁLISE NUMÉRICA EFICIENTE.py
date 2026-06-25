# ============================
# AULA 01 - FUNDAMENTOS NUMPY
# ============================

import numpy as np

# 1. Criar arrays com sequências numéricas
# arange cria uma sequência de números (início, fim, passo)
array1 = np.arange(0, 10, 1)
print("Array sequência:", array1)

# linspace cria valores igualmente espaçados
array2 = np.linspace(0, 1, 5)
print("Array linspace:", array2)

# 2. Carregar arquivos
# Exemplo: carregar dados de um arquivo CSV (simulado)
# OBS: precisa de um arquivo real para funcionar
# dados = np.loadtxt('dados.csv', delimiter=',')
# print("Dados carregados:", dados)

# 3. Verificar dimensões de um array
matriz = np.array([[1, 2, 3], [4, 5, 6]])
print("Dimensões:", matriz.shape)  # (linhas, colunas)

# 4. Transposição de um array (troca linhas por colunas)
transposta = matriz.T
print("Matriz original:\n", matriz)
print("Matriz transposta:\n", transposta)



# ============================
# AULA 02 - SELEÇÃO E ANÁLISE
# ============================

import matplotlib.pyplot as plt

array = np.array([10, 20, 30, 40, 50])

# 1. Seleções dentro de arrays
print("Primeiro elemento:", array[0])
print("Do índice 1 ao 3:", array[1:4])

# Seleção com condição
maior_que_25 = array[array > 25]
print("Valores maiores que 25:", maior_que_25)

# 2. Construir gráfico com Matplotlib
plt.plot(array)
plt.title("Exemplo de gráfico")
plt.xlabel("Índice")
plt.ylabel("Valor")
plt.show()

# 3. Comparar arrays
a = np.array([1, 2, 3])
b = np.array([1, 2, 4])

comparacao = a == b
print("Comparação elemento a elemento:", comparacao)

# 4. Verificar NaN (valores faltantes)
array_nan = np.array([1, 2, np.nan, 4])
print("Tem NaN?", np.isnan(array_nan))
print("Existe NaN no array?", np.isnan(array_nan).any())



# ============================
# AULA 03 - OPERAÇÕES E ML
# ============================

# 1. Operações entre arrays
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

print("Soma:", x + y)
print("Multiplicação:", x * y)

# 2. Norma (distância entre vetores)
# Fórmula: sqrt(soma((x - y)^2))
norma = np.linalg.norm(x - y)
print("Distância entre vetores:", norma)

# 3. Regressão linear (reta simples)
# y = ax + b

x = np.array([1, 2, 3, 4])
y = np.array([2, 4, 6, 8])

# polyfit retorna coeficientes da reta
coeficientes = np.polyfit(x, y, 1)
a, b = coeficientes

print("Coeficiente angular (a):", a)
print("Coeficiente linear (b):", b)

# Criando a reta
reta = a * x + b
print("Valores previstos:", reta)



# ============================
# AULA 04 - ALEATORIEDADE E ARQUIVOS
# ============================

# 1. Gerar números aleatórios
aleatorios = np.random.rand(5)
print("Números aleatórios:", aleatorios)

# 2. Garantir reprodutibilidade
np.random.seed(42)
aleatorios_fixos = np.random.rand(5)
print("Aleatórios com seed:", aleatorios_fixos)

# 3. Agrupar arrays
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Empilhar verticalmente
vertical = np.vstack((a, b))
print("Empilhamento vertical:\n", vertical)

# Empilhar horizontalmente
horizontal = np.hstack((a, b))
print("Empilhamento horizontal:", horizontal)

# 4. Salvar arquivos
# Salva array em arquivo .txt
np.savetxt("meu_array.txt", horizontal)

# Salva em formato binário (.npy)
np.save("meu_array.npy", horizontal)

print("Arquivos salvos com sucesso!")







