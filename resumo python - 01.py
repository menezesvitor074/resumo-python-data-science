

# len - Serve para contar quantos itens tem em algo (lista, string, etc.)

"""
nomes = ["Ana", "João", "Maria", "Carlos"]

# len conta quantos elementos existem na lista
quantidade = len(nomes)

print("Quantidade de nomes:", quantidade)
"""

# sum - Soma valores de uma lista numérica.

"""
notas = [7.5, 8.0, 9.5, 6.0]

# sum soma todos os valores da lista
total = sum(notas)

media = total / len(notas)

print("Média da turma:", media)
"""

# append - Adiciona um item no final da lista.

"""
numeros = []

# adicionando números com append
numeros.append(10)
numeros.append(20)
numeros.append(30)

print(numeros)
"""

# range - Gera uma sequência de números.

"""
# range(1, 6) vai de 1 até 5
for i in range(1, 6):
    print(i)
"""

# for - Usado para percorrer listas ou repetições. 

"""
nomes = ["Ana", "João", "Maria"]

# percorre cada item da lista
for nome in nomes:
    print(nome)
"""

# while - Repete enquanto uma condição for verdadeira.

"""
contador = 0

# enquanto contador for menor que 5, continua
while contador < 4:
    print("Contador:", contador)
    contador += 1  # importante pra não travar
"""

# break - Interrompe um loop antes de terminar.

"""
for numero in range(10):
    if numero == 5:
        print("Parou no 5!")
        break  # interrompe o loop

    print(numero)
"""

# def - Serve para criar funções (reutilizar código)

"""
# criando uma função
def calcular_media(lista):
    total = sum(lista)
    return total / len(lista)

notas = [8, 7, 9, 10]

media = calcular_media(notas)

print("Média:", media)
"""

# from - Importa partes específicas de um módulo.

"""
# importando só o randint
from random import randint

numero = randint(1, 10)

print("Número aleatório:", numero)
"""

# random - Biblioteca para gerar coisas aleatórias.

"""
import random

participantes = ["Ana", "João", "Maria", "Carlos", "Pedro"]

# sorteando um vencedor aleatório
vencedor = random.choice(participantes)

print("Participantes:", participantes)
print("Vencedor sorteado:", vencedor)

# gerando um prêmio aleatório entre 100 e 1000
premio = random.randint(100, 1000)

print("Valor do prêmio: R$", premio)

# embaralhando a lista (ordem aleatória)
random.shuffle(participantes)   

print("Ordem embaralhada:", participantes)

# O que foi usado aqui:
# random.choice() → escolhe um item aleatório da lista
# random.randint() → gera número inteiro aleatório
# random.shuffle() → embaralha a lista
"""

# randint - Gera número inteiro aleatório dentro de um intervalo.

"""
from random import randint

# número entre 1 e 100
numero = randint(1, 100)

print("Sorteado:", numero)
"""

# zip - Junta várias listas ao mesmo tempo.

"""
nomes = ["Ana", "João", "Maria"]
notas = [8, 7, 9]

# zip junta as duas listas
for nome, nota in zip(nomes, notas):
    print(f"{nome} tirou {nota}")
"""

# if - se algo for verdadeiro
# else - se algo for falso 

"""
nota = 7.5

if nota >= 7:
    print("Aprovado")
else:
    print("Reprovado")
"""

# elif - Ele é usado quando você quer testar várias condições diferentes.

"""
idade = (input("Digite sua idade: "))
idade = int(idade)


if idade < 12:
    print("Criança")
elif idade < 18:
    print("Adolescente")
elif idade < 60:
    print("Adulto")
else:
    print("Idoso")
""" 





import random

numero_secreto = random.randint(1, 5)

tentativas = 0

while True:
    chute = int(input("Digite um número de 1 a 5: "))
    tentativas += 1

    if chute == numero_secreto:
        print("Acertou!")
        print("Tentativas:", tentativas)
        break
    else:
        print("Errou, tente novamente.")


