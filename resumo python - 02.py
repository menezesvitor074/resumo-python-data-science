# Instalar e importar uma biblioteca.
# Uma biblioteca é um conjunto de códigos prontos que outras pessoas já criaram pra facilitar sua vida
# Em vez de você programar tudo do zero, você usa funções prontas.

###
# math → matemática
# random → números aleatórios
# pandas → análise de dados
# matplotlib → gráficos
###

# Como instalar uma biblioteca:

### pip install nome_da_biblioteca



###
# Como importar uma biblioteca

### import nome_da_biblioteca

"""
import math

print(math.sqrt(16))  # raiz quadrada
"""

###
# Importar só uma função específica:

### from nome_da_biblioteca import função

"""
from math import sqrt

print(sqrt(25))
"""

###
# Importar com apelido (muito usado):

### import nome_da_biblioteca as apelido
"""
import numpy as np

print(np.array([1, 2, 3]))
"""


### Exemplos práticos random
"""
import random

numero = random.randint(1, 10)
print(numero)
"""

### Exemplos práticos pandas

"""
import pandas as pd

# Criando os dados (como se viessem de um arquivo)
dados = {
    "Nome": ["João", "Maria", "José", "Ana"],
    "Nota1": [8.0, 5.5, 6.0, 9.0],
    "Nota2": [7.0, 6.5, 5.0, 10.0]
}

# Transformando em tabela (DataFrame)
df = pd.DataFrame(dados)

# Calculando a média
df["Média"] = (df["Nota1"] + df["Nota2"]) / 2

# Criando uma coluna de aprovação
df["Situação"] = df["Média"].apply(lambda x: "Aprovado" if x >= 6 else "Reprovado")

# Mostrando o resultado
print(df)
"""

### Exemplos práticos matplotlib:

"""
import matplotlib.pyplot as plt

estudantes = ['João', 'Maria', 'José']


notas = [8.5, 9, 6.5]

plt.bar(x = estudantes, height = notas)
plt.show()
"""

# Instalar uma versão específica de uma biblioteca.

### pip install nome_da_biblioteca==versao


# Atualizar versão
### pip install --upgrade pandas


# Utilizar pacotes/bibliotecas e importar métodos específicos destas.


### Exemplo 1 (básico)

"""
# Importa apenas a função sqrt (raiz quadrada) da biblioteca math
from math import sqrt

# Calcula a raiz quadrada de 25
resultado = sqrt(25)

# Exibe o resultado na tela
print(resultado)  # Saída: 5.0
"""

### Exemplo 2 (com vários métodos)

"""
# Importa duas funções da biblioteca math
from math import sqrt, pow

# sqrt = raiz quadrada
raiz = sqrt(16)  # 4.0

# pow = potência (2 elevado a 3)
potencia = pow(2, 3)  # 8.0

# Mostrando os resultados
print(f'{raiz} | {potencia}')
"""

### Exemplo 3 (com random - mais prático)

"""
# Importa apenas a função randint da biblioteca random
from random import randint

# Cria uma lista vazia para guardar números
numeros = []

# Repete 5 vezes
for i in range(5):
    # Gera um número aleatório entre 1 e 100
    numero = randint(1, 100)
    
    # Adiciona o número na lista
    numeros.append(numero)

# Mostra todos os números gerados
print("Números sorteados:", numeros)
"""

### Exemplo 4 (nível intermediário - com função)

"""
# Importa funções específicas
from random import randint
from statistics import mean  # mean = média

# Função para gerar notas aleatórias
def gerar_notas(quantidade):
    notas = []  # lista vazia
    
    for i in range(quantidade):
        # Gera uma nota entre 0 e 10
        nota = randint(0, 10)
        
        # Adiciona na lista
        notas.append(nota)
        
    return notas  # retorna a lista de notas

# Gera 5 notas
notas = gerar_notas(5)

# Calcula a média das notas
media = mean(notas)

# Exibe os resultados
print("Notas:", notas)
print("Média:", media)
"""


# ================================
# BUILT-IN FUNCTIONS
# ================================
"""
numeros = [10, 20, 30]

print(len(numeros))   # len() → quantidade de elementos
print(sum(numeros))   # sum() → soma dos valores
print(max(numeros))   # max() → maior valor
print(min(numeros))   # min() → menor valor
"""

# ================================
# FUNÇÃO SEM PARÂMETRO
# ================================
"""
def mensagem():
    print("Olá!")  # função simples, não recebe nada

mensagem()  # chama a função para mostrar a mensagem
"""

# ================================
# FUNÇÃO COM PARÂMETRO
# ================================
"""
def saudacao(nome):
    print(f"Olá, {nome}!")  # recebe um valor (nome)

saudacao("Vitor")
"""

# ================================
# FUNÇÃO SEM RETORNO
# ================================
"""
def soma1(a, b):
    print(a + b)  # apenas mostra o resultado (não retorna)

soma1(2, 3)
"""

# ================================
# FUNÇÃO COM RETORNO
# ================================
"""
def soma2(a, b):
    return a + b  # retorna o valor para ser usado depois

resultado = soma2(2, 3)
print(resultado)
"""

# ================================
# FUNÇÃO DOCUMENTADA (PROFISSIONAL)
# ================================

"""
def media(notas: list = [0]) -> float:
    
    #Calcula a média de uma lista

    #notas: lista de números
    #return: média (float)
    
    return sum(notas) / len(notas)

print(media([8, 9, 10]))
"""

# ================================
# FUNÇÃO LAMBDA (ANÔNIMA)
# ================================

dobro = lambda x: x * 2  # função rápida sem usar def

print(dobro(5))


# Lambda com lista
numeros = [1, 2, 3]

dobrados = list(map(lambda x: x * 2, numeros))
# map aplica a função lambda em cada elemento

print(dobrados)


