# ============================================================
# IMPORTAÇÃO DAS BIBLIOTECAS
# ============================================================

import pandas as pd   # Biblioteca para manipulação de dados em tabelas (DataFrames)
import numpy as np    # Biblioteca para operações numéricas e tipos de dados

# ============================================================
# CARREGAMENTO E NORMALIZAÇÃO DOS DADOS
# ============================================================

# pd.read_json(): lê um arquivo JSON e transforma em DataFrame
# r'...' → o "r" antes da string evita erros com as barras invertidas do caminho (raw string)
dados = pd.read_json(r'C:\Users\menez\OneDrive\Área de Trabalho\VITOR PYTHON\AULAS E TESTES PYTHON\07 - PYTHON PARA DADOS - PANDAS TRANSFORMAÇÃO E MANIPULAÇÃO DE DADOS\dados_hospedagem.json')

# pd.json_normalize(): "achata" colunas que contém dicionários aninhados (objetos dentro do JSON)
# dados['info_moveis'] → acessa apenas a coluna 'info_moveis' antes de normalizar
dados = pd.json_normalize(dados['info_moveis'])

# ============================================================
# LISTANDO AS COLUNAS
# ============================================================

# list() → converte o índice de colunas do DataFrame em uma lista Python comum
# dados.columns → retorna os nomes de todas as colunas do DataFrame
colunas = list(dados.columns)

# ============================================================
# EXPLODINDO E RESETANDO O ÍNDICE
# ============================================================

# .explode(): transforma cada elemento de uma lista (dentro de uma célula) em uma linha separada
# colunas[3:] → seleciona as colunas a partir do índice 3 (da 4ª coluna em diante)
dados = dados.explode(colunas[3:])

# .reset_index(): reorganiza a numeração das linhas após o explode (que bagunça os índices)
# inplace=True → aplica a alteração diretamente no DataFrame (sem precisar reatribuir)
# drop=True → descarta o índice antigo em vez de transformá-lo em uma coluna
dados.reset_index(inplace=True, drop=True)

# ============================================================
# CONVERSÃO DE TIPOS DE DADOS (COLUNAS NUMÉRICAS)
# ============================================================

# .astype(): converte o tipo de dado de uma coluna
# np.int64 → tipo inteiro de 64 bits (suporta números grandes sem erro)
dados['max_hospedes'] = dados['max_hospedes'].astype(np.int64)

# Convertendo múltiplas colunas de uma só vez usando uma lista de nomes
col_numericas = ['quantidade_banheiros', 'quantidade_quartos', 'quantidade_camas']
dados[col_numericas] = dados[col_numericas].astype(np.int64)

# np.float64 → tipo decimal de 64 bits (suporta casas decimais com precisão)
dados['avaliacao_geral'] = dados['avaliacao_geral'].astype(np.float64)

# ============================================================
# LIMPEZA E CONVERSÃO DA COLUNA 'preco'
# ============================================================

# .apply(): aplica uma função a cada elemento da coluna
# lambda x: → função anônima onde "x" representa cada valor da coluna
# .replace('$', '') → remove o símbolo de dólar do texto
# .replace(',', '') → remove as vírgulas usadas como separador de milhar
# .strip()          → remove espaços em branco no início e no fim da string
dados['preco'] = dados['preco'].apply(lambda x: x.replace('$', '').replace(',', '').strip())

# Após a limpeza do texto, converte a coluna para número decimal
dados['preco'] = dados['preco'].astype(np.float64)

# ============================================================
# LIMPEZA E CONVERSÃO DAS COLUNAS 'taxa_deposito' e 'taxa_limpeza'
# ============================================================

# .apply() nas colunas → aplica a função em cada coluna individualmente
# lambda coluna: → "coluna" representa cada uma das duas colunas selecionadas
# .map() → aplica uma função elemento a elemento dentro de cada coluna
# lambda x: float(...) → limpa o texto (igual ao preco) e já converte para float diretamente
dados[['taxa_deposito', 'taxa_limpeza']] = dados[['taxa_deposito', 'taxa_limpeza']].apply(
    lambda coluna: coluna.map(
        lambda x: float(x.replace('$', '').replace(',', '').strip())
    )
)
"""
print(dados.info())
"""

# ============================================================
# RESUMO DO QUE FOI APRENDIDO (AULAS 1 e 2 - Dados Numéricos)
# ============================================================
# - explode()       → transforma listas dentro de células em linhas separadas
# - astype()        → converte o tipo de dado de uma coluna (ex: texto → inteiro/decimal)
# - apply()         → aplica uma função em cada elemento ou coluna
# - map()           → aplica uma função elemento a elemento dentro de uma coluna
# - reset_index()   → reorganiza os índices após transformações que os desorganizam
# =============================================================


# AULA 3 - Dados Textuais


# ============================================================
# LIMPEZA E TOKENIZAÇÃO DA COLUNA 'descricao_local'
# ============================================================

# .str.lower() → converte todos os caracteres da coluna para letras minúsculas
# Isso padroniza o texto (ex: "Ótimo Local" vira "ótimo local")
dados['descricao_local'] = dados['descricao_local'].str.lower()

# .str.replace() → substitui partes do texto usando um padrão (regex ou texto simples)
# r'[^a-zA-Z0-9\-\']' → expressão regular que representa "tudo que NÃO for":
#   a-zA-Z → letras maiúsculas e minúsculas
#   0-9    → números
#   \-     → hífen ( - )
#   \'     → apóstrofo ( ' )
# O ^ dentro do [] significa negação: qualquer caractere fora desse grupo será substituído
# ' ' → substitui os caracteres indesejados por um espaço em branco
# regex=True → indica que o primeiro argumento é uma expressão regular (não texto simples)
dados['descricao_local'] = dados['descricao_local'].str.replace(r"[^a-zA-Z0-9\-\']", ' ', regex=True)

# Essa linha remove hífens que estão "soltos" (sem palavra antes ou depois)
# r'(?<!\w)-(?!\w)' → expressão regular com lookaround (verificação de contexto):
#   (?<!\w) → "lookbehind negativo": garante que NÃO há uma letra/número ANTES do hífen
#   -       → o hífen em si
#   (?!\w)  → "lookahead negativo": garante que NÃO há uma letra/número DEPOIS do hífen
# Ou seja: hífens como em "guarda-roupa" são mantidos, mas " - " solto vira espaço
# ' ' → substitui o hífen solto por espaço
dados['descricao_local'] = dados['descricao_local'].str.replace(r'(?<!\w)-(?!\w)', ' ', regex=True)

# .str.split() → divide a string em uma lista de palavras, quebrando nos espaços em branco
# Esse processo se chama TOKENIZAÇÃO: transformar um texto em uma lista de tokens (palavras)
# Exemplo: "ótimo local tranquilo" → ['ótimo', 'local', 'tranquilo']
dados['descricao_local'] = dados['descricao_local'].str.split()

# ============================================================
# LIMPEZA E TOKENIZAÇÃO DA COLUNA 'comodidades'
# ============================================================

# r'\{|}|\"' → expressão regular com alternância ( | significa "ou"):
#   \{  → chave de abertura  {  (escapada com \ pois { tem significado especial em regex)
#   }   → chave de fechamento }
#   \"  → aspas duplas "
# '' → substitui todos esses caracteres por nada (ou seja, os apaga)
# Isso limpa o formato JSON que vem assim: {"TV","Wifi","Ar-condicionado"}
dados['comodidades'] = dados['comodidades'].str.replace(r'\{|}|\"', '', regex=True)

# .str.split(r',') → divide a string em uma lista, quebrando a cada vírgula
# Exemplo: "TV,Wifi,Ar-condicionado" → ['TV', 'Wifi', 'Ar-condicionado']
dados['comodidades'] = dados['comodidades'].str.split(r',')


"""
print(dados.head())
"""

# ============================================================
# RESUMO DO QUE FOI APRENDIDO (AULA 3 - Dados Textuais)
# ============================================================
# - .str.lower()    → padroniza o texto em minúsculas
# - .str.replace()  → remove ou substitui caracteres indesejados (com suporte a regex)
# - regex (expressões regulares) → padrões para identificar e manipular partes do texto
# - lookaround      → verificação de contexto no regex (o que vem antes/depois do padrão)
# - .str.split()    → divide strings em listas (tokenização)
# ============================================================


# ============================================================
# AULA 4 - Dados de Tempo
# ============================================================

# ============================================================
# CARREGAMENTO DOS DADOS
# ============================================================

# pd.read_json() → lê um arquivo JSON e transforma em DataFrame
# r'...' → raw string: o "r" evita que as barras invertidas do caminho causem erros
dt_data = pd.read_json(r'C:\Users\menez\OneDrive\Área de Trabalho\VITOR PYTHON\AULAS E TESTES PYTHON\07 - PYTHON PARA DADOS - PANDAS TRANSFORMAÇÃO E MANIPULAÇÃO DE DADOS\moveis_disponiveis.json')

# ============================================================
# CONVERSÃO DA COLUNA PARA DATETIME
# ============================================================

# pd.to_datetime() → converte uma coluna de texto (string) para o tipo datetime do pandas
# Sem essa conversão, a coluna 'data' seria tratada como texto simples
# e não seria possível usar os métodos de data (.dt.*)
# Exemplo: '2021-03-15' (texto) → Timestamp('2021-03-15') (datetime)
dt_data['data'] = pd.to_datetime(dt_data['data'])

# ============================================================
# AGRUPAMENTO E SOMA POR MÊS/ANO
# ============================================================

# .groupby() → agrupa as linhas do DataFrame por um critério
# dt_data['data'].dt → acessa o "acessor" de datetime da coluna (habilita métodos de data)
# .dt.strftime('%y-%m') → formata cada data como string no padrão 'ano-mês':
#   %y → ano com 2 dígitos  (ex: 2021 → '21')
#   %m → mês com 2 dígitos  (ex: março → '03')
#   Resultado: cada data vira uma chave de grupo como '21-03', '21-04', etc.
# ['vaga_disponivel'] → após o agrupamento, seleciona apenas essa coluna para operar
# .sum() → soma todos os valores de 'vaga_disponivel' dentro de cada grupo (mês/ano)
subset = dt_data.groupby(dt_data['data'].dt.strftime('%y-%m'))['vaga_disponivel'].sum()



# .head() → exibe as 5 primeiras linhas do DataFrame original
print(dt_data.head())

# .info() → exibe um resumo do DataFrame: nomes das colunas, tipos de dados e valores nulos
# Útil para confirmar que a coluna 'data' foi convertida corretamente para datetime64
print(dt_data.info())

# Exibe o resultado do agrupamento: total de vagas disponíveis por mês/ano
print(subset)

# ============================================================
# RESUMO DO QUE FOI APRENDIDO (AULA 4 - Dados de Tempo)
# ============================================================
# - pd.to_datetime()   → converte texto para o tipo datetime (reconhecido como data/hora)
# - .dt                → acessor que libera métodos exclusivos para colunas datetime
# - .dt.strftime()     → formata datas como string usando códigos de formato (%y, %m, %d...)
# - .groupby()         → agrupa linhas por um critério para aplicar operações por grupo
# - .sum()             → soma os valores do grupo selecionado
# ============================================================