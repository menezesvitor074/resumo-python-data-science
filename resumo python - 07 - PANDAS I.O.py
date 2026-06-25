# ============================================================
# PANDAS I/O - RESUMO DE REVISÃO
# Tudo que foi aprendido até aqui, em ordem.
# ============================================================

import pandas as pd


# ============================================================
# AULA 01 - LEITURA DE ARQUIVOS CSV
# O que aprendemos?
# - Ler arquivos CSV
# - Escolher separador
# - Ler linhas específicas
# - Selecionar colunas
# - Salvar arquivos CSV
# ============================================================
"""
print('\n========== CSV ==========\n')

url = 'https://raw.githubusercontent.com/alura-cursos/Pandas/main/superstore_data.csv'


# pd.read_csv()
# Lê arquivos CSV e transforma em DataFrame
dados_csv = pd.read_csv(url)


# .head()
# Mostra as primeiras 5 linhas
print(dados_csv.head())


# sep=';'
# Define o separador do arquivo
url_2 = 'https://raw.githubusercontent.com/alura-cursos/Pandas/main/superstore_data_ponto_virgula.csv'

dados_ponto_virgula = pd.read_csv(
    url_2,
    sep=';'
)

print(dados_ponto_virgula.head())


# nrows=
# Escolhe quantas linhas queremos visualizar
primeiras_linhas = pd.read_csv(
    url_2,
    sep=';',
    nrows=3
)

print(primeiras_linhas)


# usecols=
# Seleciona apenas colunas específicas
colunas = pd.read_csv(
    url_2,
    sep=';',
    usecols=[0, 1, 2]
)

print(colunas.head())


# to_csv()
# Salva um novo arquivo CSV
colunas.to_csv(
    'dados_csv.csv',
    index=False
)
"""


# ============================================================
# AULA 02 - UTILIZANDO PLANILHAS
# O que aprendemos?
# - Ler arquivos Excel
# - Ver abas da planilha
# - Ler abas específicas
# - Ler intervalos específicos
# - Salvar planilhas
# ============================================================
"""
print('\n========== EXCEL ==========\n')

url_excel = 'https://github.com/alura-cursos/Pandas/blob/main/emissoes_CO2.xlsx?raw=true'


# read_excel()
# Lê arquivos Excel
# engine='openpyxl' evita erros em versões mais novas do Python
dados_excel = pd.read_excel(
    url_excel,
    engine='openpyxl'
)

print(dados_excel.head())


# ExcelFile().sheet_names
# Mostra todas as abas da planilha
print(
    pd.ExcelFile(
        url_excel,
        engine='openpyxl'
    ).sheet_names
)


# sheet_name=
# Escolhe qual aba queremos ler
percapita = pd.read_excel(
    url_excel,
    sheet_name='emissoes_percapita',
    engine='openpyxl'
)

print(percapita.head())


# usecols + nrows
# Seleciona colunas e linhas específicas
intervalo = pd.read_excel(
    url_excel,
    sheet_name='emissoes_CO2',
    usecols='A:D',
    nrows=5,
    engine='openpyxl'
)

print(intervalo)


# copy()
# Cria uma cópia do DataFrame
arquivo = percapita.copy()


# to_excel()
# Salva uma nova planilha
arquivo.to_excel(
    'co2.xlsx',
    index=False
)
"""


# ============================================================
# AULA 03 - MANIPULANDO JSON
# O que aprendemos?
# - Ler JSON
# - Normalizar JSON
# - Salvar JSON
# ============================================================
"""
print('\n========== JSON ==========\n')

url_json = 'https://raw.githubusercontent.com/alura-cursos/Pandas/main/pacientes.json'


# read_json()
# Lê arquivos JSON
dados_json = pd.read_json(
    url_json
)

print(dados_json)


# copy()
# Criamos uma cópia para manipulação
# O json_normalize() poderia gerar erro aqui,
# porque dados_json já está em formato DataFrame
dados_normalizados = dados_json.copy()


# Facilita a análise dos dados
print(dados_normalizados)


# to_json()
# Salva arquivo JSON
dados_normalizados.to_json(
    'pacientes.json'
)
"""


# ============================================================
# AULA 04 - HTML E XML
# O que aprendemos?
# - Ler tabelas HTML
# - Identificar quantas tabelas existem
# - Ler XML
# - Salvar HTML e XML
# ============================================================
"""
print('\n========== HTML ==========\n')


# read_html()
# Lê tabelas de páginas web ou arquivos HTML
tabelas_html = pd.read_html(
    'https://pt.wikipedia.org/wiki/Lista_de_filmes_de_maior_bilheteria'
)


# len()
# Mostra quantas tabelas foram encontradas
print(
    len(
        tabelas_html
    )
)


# [0]
# Seleciona a primeira tabela
filmes = tabelas_html[0]

print(
    filmes.head()
)


# to_html()
# Salva tabela em HTML
filmes.to_html(
    'filmes.html',
    index=False
)



print('\n========== XML ==========\n')


# Criando dados para exemplo
dados_teste = pd.DataFrame({

    'Nome': ['Vitor', 'Ana'],
    'Idade': [19, 25]

})


# to_xml()
# Salva em XML
dados_teste.to_xml(
    'pessoas.xml',
    index=False
)


# read_xml()
# Lê arquivos XML
dados_xml = pd.read_xml(
    'pessoas.xml'
)

print(dados_xml)
"""


# ============================================================
# AULA 05 - BANCO DE DADOS
# O que aprendemos?
# - Criar banco local
# - Inserir dados
# - Fazer consultas
# - Atualizar e remover registros
# ============================================================
"""
print('\n========== BANCO DE DADOS ==========\n')

from sqlalchemy import (
    create_engine,
    inspect,
    text
)


# create_engine()
# Cria conexão com banco SQLite temporário
engine = create_engine(
    'sqlite:///:memory:'
)


# Criando DataFrame para exemplo
clientes = pd.DataFrame({

    'ID_Cliente': [1, 2, 3],

    'Nome': [
        'Vitor',
        'Ana',
        'Carlos'
    ],

    'Categoria_de_renda': [
        'Empregado',
        'Autonomo',
        'Empregado'
    ]

})


# to_sql()
# Envia DataFrame para o banco
clientes.to_sql(
    'Clientes',
    engine,
    index=False,
    if_exists='replace'
)


# inspect()
# Permite inspecionar o banco
inspector = inspect(
    engine
)

print(
    inspector.get_table_names()
)


# SELECT
# Seleciona dados da tabela
query = '''
SELECT * FROM Clientes
'''

dados_banco = pd.read_sql(
    query,
    engine
)

print(dados_banco)


# UPDATE
# Atualiza dados existentes
query = '''
UPDATE Clientes
SET Nome = "Pedro"
WHERE ID_Cliente = 1
'''

with engine.begin() as conn:

    conn.execute(
        text(query)
    )


# DELETE
# Remove registros
query = '''
DELETE FROM Clientes
WHERE ID_Cliente = 2
'''

with engine.begin() as conn:

    conn.execute(
        text(query)
    )


# Resultado final
print(
    pd.read_sql_table(
        'Clientes',
        engine
    )
)

print('\n========== FIM ==========')
"""


# ============================================================
# FUNÇÕES EXTRAS IMPORTANTES
# Você vai usar isso praticamente em todo projeto
# ============================================================

"""
print('\n========== EXPLORANDO DADOS ==========\n')

url = 'https://raw.githubusercontent.com/alura-cursos/Pandas/main/superstore_data.csv'

dados = pd.read_csv(url)


# .head()
# Mostra as primeiras 5 linhas
print('\nPrimeiras linhas:')
print(dados.head())


# .tail()
# Mostra as últimas 5 linhas
print('\nÚltimas linhas:')
print(dados.tail())


# .shape
# Mostra (linhas, colunas)
print('\nFormato do DataFrame:')
print(dados.shape)


# .columns
# Mostra o nome das colunas
print('\nColunas:')
print(dados.columns)


# .dtypes
# Mostra o tipo de cada coluna
print('\nTipos das colunas:')
print(dados.dtypes)


# .info()
# Mostra resumo geral do DataFrame:
# quantidade de valores preenchidos,
# tipo de cada coluna,
# memória utilizada
print('\nInformações gerais:')
print(dados.info())


# .copy()
# Cria uma cópia independente do DataFrame
copia_dados = dados.copy()

print('\nCópia criada com sucesso!')
"""
