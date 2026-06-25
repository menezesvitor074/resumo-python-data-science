


"""
# =========================================
# LISTAS DE LISTAS E LISTAS DE TUPLAS
# =========================================

# lista de listas
notas = [
    [8, 9, 10],
    [7, 6, 5]
]

# lista de tuplas
alunos = [
    ("João", 8),
    ("Maria", 9)
]


# =========================================
# ACESSAR ELEMENTOS (lista de listas)
# =========================================

print(notas[0])      # acessa a primeira lista → [8, 9, 10]
print(notas[0][1])   # acessa elemento específico → 9

"""

# =========================================
# LIST COMPREHENSION (criar listas)
# =========================================
"""
# forma normal
numeros = []
for i in range(5):
    numeros.append(i)

# mesma coisa com list comprehension
numeros2 = [i for i in range(5)]  # cria lista de 0 a 4

# com condição
pares = [i for i in range(10) if i % 2 == 0]  # só pares

print(numeros2)
print(pares)
"""

# =========================================
# DICT COMPREHENSION (criar dicionários)
# =========================================

"""
# cria dicionário com número e seu quadrado
quadrados = {x: x**2 for x in range(5)}

print(quadrados)  # {0:0, 1:1, 2:4, ...}
"""

# =========================================
# LISTAS DE LISTAS DENTRO DE DICIONÁRIOS
# =========================================
"""
turma = {
    "João": [8, 9, 10],
    "Maria": [7, 6, 8]
}

# acessando
print(turma["João"])      # lista de notas
print(turma["João"][0])   # primeira nota → 8
"""

# =========================================
# ADICIONAR NOVO REGISTRO (chave/valor)
# =========================================
"""
turma = {}
turma["Ana"] = [9, 9, 10]  # adiciona nova chave com valor

print(turma)
"""

# =========================================
# EXTRA (muito útil em prova)
# =========================================
"""
# calcular média de cada aluno
medias = {}
medias = {nome: sum(notas)/len(notas) for nome, notas in turma.items()}

print(medias)
"""

# Resumo rápido

# Lista de listas → [[...], [...]]
# Lista de tuplas → [("nome", valor)]
# Acesso → lista[i][j]
# List comprehension → forma rápida de criar listas
# Dict comprehension → criar dicionários automaticamente
# Dicionário com listas → muito usado em dados reais
# dict["chave"] = valor → adiciona novo item


##########################################################################################################################


# =========================================
# TIPOS DE ERROS / EXCEÇÕES
# =========================================

# Exemplos comuns:
# ValueError → valor inválido
# TypeError → tipo errado
# ZeroDivisionError → divisão por zero
# IndexError → índice inexistente
# KeyError → chave inexistente em dicionário

# exemplo de erro:
# int("abc") → ValueError


# =========================================
# TRY / EXCEPT (tratamento básico)
# =========================================
"""
try:
    valor = int(input("Digite um número: "))  # pode dar erro se não for número
    print(valor)
except ValueError:
    print("Entrada inválida!")  # trata erro específico
"""

# =========================================
# TRY / EXCEPT / ELSE / FINALLY
# =========================================
"""
try:
    numero = int(input("Digite um número: "))
except ValueError:
    print("Erro: não é um número")

else:
    # só executa se NÃO houver erro
    print(f"Número digitado: {numero}")

finally:
    # sempre executa (com erro ou sem erro)
    print("Fim do programa")
"""

# =========================================
# MÚLTIPLOS EXCEPT
# =========================================
"""
try:
    a = int(input("Digite A: "))
    b = int(input("Digite B: "))
    print(a / b)  # pode dar divisão por zero

except ValueError:
    print("Digite apenas números!")

except ZeroDivisionError:
    print("Não pode dividir por zero!")
"""

# =========================================
# CRIANDO SUA PRÓPRIA EXCEÇÃO
# =========================================
"""
def sacar(valor):
    saldo = 100

    if valor > saldo:
        # gera erro manualmente
        raise ValueError("Saldo insuficiente!")

    return saldo - valor

# teste
try:
    print(sacar(150))
except ValueError as erro:
    print(erro)  # mostra mensagem personalizada
"""

# =========================================
# EXEMPLO COMPLETO (nível prova)
# =========================================

def media(notas: list) -> float:
    # validação personalizada
    if len(notas) == 0:
        raise ValueError("Lista vazia!")

    return sum(notas) / len(notas)

try:
    lista = [10, 8, 9]
    print(media(lista))

except ValueError as erro:
    print(f"Erro: {erro}")


# Resumo rápido

# Erros comuns → ValueError, TypeError, ZeroDivisionError, etc.
# try → tenta executar
# except → trata erro
# else → executa se NÃO houver erro
# finally → sempre executa
# raise → cria seu próprio erro
