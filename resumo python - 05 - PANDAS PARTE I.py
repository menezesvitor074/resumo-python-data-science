



import pandas as pd
import matplotlib.pyplot as plt

# Lê o arquivo CSV da internet e cria um DataFrame
url = 'https://raw.githubusercontent.com/alura-cursos/pandas-conhecendo-a-biblioteca/main/base-de-dados/aluguel.csv'
df = pd.read_csv(url, sep=';')

# Mostra as 5 primeiras linhas
print(df.head())

# Mostra quantidade de linhas e colunas
print(df.shape)

# Exibe resumo das colunas e tipos de dados
print(df.info())

# Calcula a média da coluna Valor
print(df['Valor'].mean())

# Agrupa por Tipo e calcula média do Valor
print(df.groupby('Tipo')[['Valor']].mean())

# Mostra valores únicos da coluna Tipo
print(df['Tipo'].unique())

# Lista de imóveis comerciais
comerciais = [
    'Conjunto Comercial/Sala',
    'Prédio Inteiro',
    'Loja/Salão'
]

# Remove imóveis comerciais
df = df.query('@comerciais not in Tipo')

# Mantém apenas apartamentos
df = df.query('Tipo == "Apartamento"')

# Conta valores nulos em cada coluna
print(df.isnull().sum())

# Preenche valores nulos com zero
df = df.fillna(0)

# Remove linhas com Valor ou Condominio igual a zero
df = df.query('Valor > 0 and Condominio > 0')

# Filtra apartamentos de 1 quarto com aluguel menor que 1200
df_barato = df[(df['Quartos'] == 1) & (df['Valor'] < 1200)]

# Filtra apartamentos grandes e baratos
df_grande = df[
    (df['Quartos'] >= 3) &
    (df['Valor'] < 3000) &
    (df['Area'] > 70)
]

# Conta quantidade de imóveis por número de quartos
print(df['Quartos'].value_counts())

# Calcula média do aluguel por quartos
media = df.groupby('Quartos')['Valor'].mean()

# Cria gráfico de barras
media.plot(kind='bar', figsize=(8,5))

# Mostra gráfico na tela
plt.show()

# Salva novo arquivo CSV sem índice
df.to_csv('dados_apartamentos.csv', index=False)



##############################################################################################################################################################################################################################################################################################################################################################################################################
# O Pandas fornece diversas funções para importar e exportar dados em diferentes formatos. As principais funções do Pandas para importar dados são as seguintes:

# read_csv(): Essa função é usada para ler arquivos CSV (Comma Separated Values), que são arquivos de texto que contêm dados separados por vírgulas. É possível passar diversos parâmetros para personalizar a leitura do csv, como delimitador, cabeçalho, tipo de encoding, entre outros.

# read_excel(): Essa função é usada para ler arquivos do Excel (.xls ou .xlsx) e criar um DataFrame a partir dos dados.

# read_json(): Essa função é usada para ler arquivos JSON (JavaScript Object Notation), que são arquivos de texto que contêm dados em formato de objeto JavaScript.

# read_html(): Essa função é usada para ler tabelas HTML, que são estruturas de dados organizadas em formato de tabela em uma página da web.

# read_sql(): Essa função é usada para ler dados de um banco de dados relacional, como o MySQL, PostgreSQL e SQL Server. O Pandas é capaz de importar dados de diferentes formas, permitindo ajustar parâmetros como a consulta, o nome da tabela e o tipo de dados das colunas.
#################################################################################################################################################################################################################################################################################################################################################################################################################





######################################################################################################################################################################
# O Pandas oferece diversos métodos para salvar arquivos em diferentes formatos. Alguns exemplos são:

# to_csv(): salva o DataFrame em um arquivo CSV (Comma-Separated Values);
# to_excel(): salva o DataFrame em um arquivo Excel;
# to_json(): salva o DataFrame em um arquivo JSON (JavaScript Object Notation).
#######################################################################################################################################################################





