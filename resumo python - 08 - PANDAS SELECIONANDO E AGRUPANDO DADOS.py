# =============================================================
# IMPORTS
# =============================================================

import matplotlib.pyplot as plt    # Gráficos estáticos — apelidado de plt por convenção
import matplotlib.ticker as mticker # Formata os valores nos eixos dos gráficos (ex: 300000 → 300K)
import pandas as pd                 # Manipulação de tabelas de dados — apelidado de pd por convenção
import plotly.express as px         # Gráficos interativos (zoom, hover, etc.) — apelidado de px


# =============================================================
# AULA 1 — CONHECENDO OS DADOS
# =============================================================

emissoes_gases = pd.read_excel(r'C:\Users\menez\OneDrive\Área de Trabalho\VITOR PYTHON\AULAS E TESTES PYTHON\06 - PYTHON PARA DADOS - PANDAS SELECIONANDO E AGRUPANDO DADOS\1-SEEG10_GERAL-BR_UF_2022.10.27-FINAL-SITE.xlsx',sheet_name='GEE Estados')  

# Lê um arquivo .xlsx e transforma em DataFrame (tabela)
# Caminho do arquivo — o r'' evita que \ seja interpretado como caractere especial
# sheet_name='GEE Estados' Define qual aba do Excel será lida




# ---------------------------------------------------------------

emissoes_gases.info()
# Exibe um resumo do DataFrame:
# número de linhas, colunas, tipo de dado de cada coluna e se há valores nulos

# ---------------------------------------------------------------

emissoes_gases['Emissão / Remoção / Bunker'].unique()
# ['Emissão / Remoção / Bunker'] → seleciona a coluna com esse nome
# .unique()                      → retorna os valores que aparecem, sem repetição

# ---------------------------------------------------------------

(emissoes_gases['Emissão / Remoção / Bunker'] == 'Remoção NCI') | (emissoes_gases['Emissão / Remoção / Bunker'] == 'Remoção')
# == 'Remoção NCI' → verifica se cada valor é igual a 'Remoção NCI' (retorna True ou False por linha)
# |                → operador lógico OU — a condição é True se qualquer lado for True

# ---------------------------------------------------------------

emissoes_gases[emissoes_gases['Emissão / Remoção / Bunker'].isin(['Remoção NCI', 'Remoção'])]
# .isin([...])      → verifica se o valor está dentro da lista — forma mais limpa que múltiplos == com |
# emissoes_gases[]  → filtra o DataFrame, mantendo apenas as linhas onde a condição é True

# ---------------------------------------------------------------

emissoes_gases.loc[
    emissoes_gases['Emissão / Remoção / Bunker'].isin(['Remoção NCI', 'Remoção']),  # linhas: condição booleana
    1970:2021                                                                          # colunas: do ano 1970 ao 2021
].max()
# .loc[linhas, colunas] → acessa linhas e colunas ao mesmo tempo pelo nome/rótulo
# .max()                → retorna o valor máximo de cada coluna selecionada

# ---------------------------------------------------------------

emissoes_gases.loc[emissoes_gases['Emissão / Remoção / Bunker'] == 'Bunker', 'Estado'].unique()
# Filtra as linhas onde o tipo é 'Bunker' e retorna os estados únicos nessas linhas

# ---------------------------------------------------------------

emissoes_gases = emissoes_gases[emissoes_gases['Emissão / Remoção / Bunker'] == 'Emissão']
# Sobrescreve o DataFrame com uma versão filtrada — mantém apenas as linhas de emissão

# ---------------------------------------------------------------

emissoes_gases = emissoes_gases.drop(columns='Emissão / Remoção / Bunker')
# .drop()     → remove linhas ou colunas do DataFrame
# columns=    → indica que estamos removendo uma coluna (e não uma linha)


# =============================================================
# AULA 2 — AGRUPAMENTO DE DADOS
# =============================================================

emissoes_gases.loc[:, 'Nível 1 - Setor':'Produto'].columns
colunas_info = list(emissoes_gases.loc[:, 'Nível 1 - Setor':'Produto'].columns)
# .loc[:, 'A':'B'] → seleciona todas as linhas (:) e as colunas de 'A' até 'B'
# .columns         → retorna os nomes das colunas selecionadas
# list(...)        → converte o resultado para uma lista Python

emissoes_gases.loc[:, 1970:2021].columns
colunas_emissoes = list(emissoes_gases.loc[:, 1970:2021].columns)
# Mesmo conceito — seleciona as colunas numéricas dos anos de 1970 a 2021

# ---------------------------------------------------------------

emissoes_por_ano = emissoes_gases.melt(  # Transforma formato largo (wide) em longo (long) — "empilha" colunas em linhas
    id_vars=colunas_info,                # Colunas que NÃO serão transformadas — servem como identificadores
    value_vars=colunas_emissoes,         # Colunas que SERÃO transformadas em linhas (os anos)
    var_name='Ano',                      # Nome da nova coluna que guardará os nomes das colunas antigas (os anos)
    value_name='Emissões'                # Nome da nova coluna que guardará os valores de cada coluna
)

# ---------------------------------------------------------------

emissoes_por_ano.groupby('Gás').groups
# .groupby('Gás') → agrupa as linhas pelo valor da coluna 'Gás'
# .groups         → retorna um dicionário: chave = valor do grupo, valor = índices das linhas daquele grupo

emissoes_por_ano.groupby('Gás').get_group('CO2 (t)')
# .get_group('CO2 (t)') → retorna apenas as linhas onde 'Gás' é igual a 'CO2 (t)'

emissoes_por_ano.groupby('Gás').sum(numeric_only=True)
# numeric_only=True → soma apenas as colunas com valores numéricos, ignorando texto

emissoes_por_ano.groupby('Gás')[['Emissões']].sum()
# [['Emissões']] → seleciona apenas a coluna 'Emissões' (duplo colchete mantém o resultado como DataFrame)
# .sum()         → soma os valores de emissão de cada grupo

# ---------------------------------------------------------------

emissoes_por_gas = emissoes_por_ano.groupby('Gás')[['Emissões']].sum().sort_values('Emissões', ascending=False)
# .sort_values('Emissões', ascending=False) → ordena do maior para o menor valor de emissão

# ---------------------------------------------------------------

emissoes_por_gas.plot(kind='barh', figsize=(10, 6))  # kind='barh' → gráfico de barras horizontais; figsize → largura x altura em polegadas
plt.show()                                            # Exibe o gráfico na tela

# ---------------------------------------------------------------

print(f'A emissão de CO2 corresponde a {float((emissoes_por_gas.iloc[0:9].sum() / emissoes_por_gas.sum()).iloc[0]) * 100:.2f}% de emissão total de gases estufa no Brasil de 1970 a 2021.')
# .iloc[0:9]   → seleciona as primeiras 9 linhas pelo índice numérico (posição)
# .sum()       → soma os valores
# / .sum()     → divide pelo total geral para obter a proporção
# * 100        → converte para porcentagem
# :.2f         → formata o número com 2 casas decimais


# =============================================================
# AULA 3 — AGRUPAMENTOS MULTI-INDEX
# =============================================================

emissao_por_setor = emissoes_por_ano.groupby(
    ['Gás', 'Nível 1 - Setor']  # Agrupa por duas colunas — cria índice com dois níveis (multi-index)
)[['Emissões']].sum()

# ---------------------------------------------------------------

gas_por_setor = emissao_por_setor.groupby(level=0).idxmax()
# .groupby(level=0) → agrupa pelo PRIMEIRO nível do índice (o gás)
# .idxmax()         → retorna o ÍNDICE (combinação gás + setor) onde o valor é máximo em cada grupo

# ---------------------------------------------------------------

setor_maior = emissao_por_setor.groupby(level=0).idxmax()  # Setor com maior emissão por gás
valor_maior = emissao_por_setor.groupby(level=0).max()     # Valor máximo de emissão por gás

resultado = setor_maior.copy()             # .copy() → cria cópia independente — sem isso, alterar resultado alteraria setor_maior também
resultado['Emissões'] = valor_maior['Emissões']  # Adiciona os valores máximos ao lado do setor correspondente

# ---------------------------------------------------------------

resultado = emissao_por_setor.groupby(level=0).max()['Emissões']   # Valor máximo de emissão por gás
tabela_final = emissao_por_setor.groupby(level=0).idxmax()          # Setor com maior emissão por gás

tabela_final.insert(
    1,                          # Posição onde a coluna será inserida (índice 1 = segunda coluna)
    'Quantidade de Emissão',    # Nome da nova coluna
    resultado                   # Valores que preencherão a nova coluna
)

# ---------------------------------------------------------------

gas_por_setor = emissao_por_setor.swaplevel(0, 1).groupby(level=0).idxmax()
# .swaplevel(0, 1) → troca o nível 0 pelo nível 1 no índice (inverte a hierarquia gás/setor)
# após a troca, o nível 0 passa a ser o setor — então groupby(level=0) agrupa por setor

# ---------------------------------------------------------------

emissoes_por_ano.groupby('Ano')[['Emissões']].mean().plot(kind='line', figsize=(10, 6))
plt.show()
# .mean()      → calcula a média dos valores de emissão para cada grupo
# kind='line'  → gráfico de linha

emissoes_por_ano.groupby('Ano')[['Emissões']].mean().idxmax()
# .idxmax() → retorna o índice (o ano) onde a média de emissões é máxima

emissoes_por_ano.groupby(['Ano', 'Gás'])[['Emissões']].mean()
# Agrupa por ano E gás simultaneamente, calculando a média de emissão para cada combinação

# ---------------------------------------------------------------

media_emissoes_anual = emissoes_por_ano.groupby(['Ano', 'Gás'])[['Emissões']].mean().reset_index()
# .reset_index() → transforma os índices de volta em colunas comuns, facilitando a manipulação

# ---------------------------------------------------------------

media_emissoes_anual = media_emissoes_anual.pivot_table(
    index='Ano',        # Coluna que se tornará o índice (linhas) da nova tabela
    columns='Gás',      # Coluna cujos valores se tornarão os nomes das colunas
    values='Emissões'   # Valores que preencherão as células da tabela
)

# ---------------------------------------------------------------

gases = emissoes_por_ano.groupby(['Ano', 'Gás'])['Emissões'].mean().unstack()
# .unstack() → transforma o último nível do índice (Gás) em colunas — equivale ao pivot_table acima

ax = gases.plot(
    subplots=True,                      # Cria um gráfico separado para cada coluna (cada gás)
    figsize=(14, len(gases.columns)*5), # Largura 14; altura calculada dinamicamente conforme o número de gases
    legend=True                         # Exibe legenda em cada subgráfico
)

for a in ax:                                        # Itera sobre cada subgráfico
    a.yaxis.set_major_formatter(
        mticker.FuncFormatter(                      # Define como os valores do eixo Y serão exibidos
            lambda x, _: f'{x/1000:.0f}K'          # x = valor do eixo; _ = posição (ignorada)
            if x >= 1000 else f'{x:.0f}'            # Se >= 1000: divide por 1000 e adiciona K (ex: 300000 → 300K)
        )
    )
    a.grid(True, linestyle='--', alpha=0.5)         # Grade tracejada com 50% de transparência

plt.subplots_adjust(hspace=0.6)  # Controla o espaço vertical entre subplots
plt.show()


# =============================================================
# AULA 4 — UNIDADE DE DADOS
# =============================================================

# ------------------------------------------------------------
# CARREGAMENTO DOS DADOS
# ------------------------------------------------------------

populacao_estados = pd.read_excel(r'C:\Users\menez\OneDrive\Área de Trabalho\VITOR PYTHON\AULAS E TESTES PYTHON\06 - PYTHON PARA DADOS - PANDAS SELECIONANDO E AGRUPANDO DADOS\POP2022_Municipios.xls', header=1, skipfooter=34)
# header=1, Os nomes das colunas estão na SEGUNDA linha do arquivo (índice 1)
# skipfooter=34 Ignora as últimas 34 linhas (notas de rodapé)


# ------------------------------------------------------------
# TRATAMENTO DA TABELA DE POPULAÇÃO
# ------------------------------------------------------------

populacao_estados.columns = populacao_estados.columns.str.strip()
# .columns    → acessa os nomes das colunas
# .str.strip() → remove espaços em branco no início e no fim de cada nome de coluna

# ---------------------------------------------------------------

populacao_estados['POPULAÇÃO'] = populacao_estados['POPULAÇÃO'].astype(str)
# .astype(str) → converte os valores para texto (string), necessário para usar .replace() com regex

# ---------------------------------------------------------------

populacao_estados = populacao_estados.assign(      # Cria novas colunas sem modificar o original diretamente
    populacao_sem_parenteses=populacao_estados['POPULAÇÃO'].replace(
        r'\(\d{1,2}\)', '',  # Regex: \( = parêntese aberto | \d{1,2} = 1 ou 2 dígitos | \) = parêntese fechado
        regex=True           # Ativa interpretação de expressão regular
    ),
    populacao=lambda x: x.loc[:, 'populacao_sem_parenteses'].str.replace(
        '.', '',        # Remove os pontos de milhar (ex: 1.234.567 → 1234567)
        regex=False     # Trata o '.' como ponto literal, não como regex
    )
    # lambda x: ... → função anônima de uma linha; x representa o DataFrame atual dentro do .assign()
)

# ---------------------------------------------------------------

populacao_estados = populacao_estados.astype({'populacao': 'int64'})
# .astype({'coluna': 'tipo'}) → converte a coluna para inteiro de 64 bits, necessário para somar corretamente

# ---------------------------------------------------------------

populacao_estados = populacao_estados.groupby('UF')[['populacao']].sum().reset_index()
# groupby('UF')    → agrupa os municípios pelo estado
# .sum()           → soma a população de todos os municípios de cada estado
# .reset_index()   → transforma 'UF' de índice de volta para coluna comum

# ------------------------------------------------------------
# TRATAMENTO DA TABELA DE EMISSÕES
# ------------------------------------------------------------

emissao_estados = (
    emissoes_por_ano[emissoes_por_ano['Ano'] == 2021]  # Filtra apenas os dados do ano 2021
    .groupby('Estado')[['Emissões']]                    # Agrupa por estado
    .sum()                                              # Soma as emissões de cada estado
    .reset_index()                                      # Transforma o índice em coluna
)

# ------------------------------------------------------------
# PADRONIZAÇÃO E JUNÇÃO DAS TABELAS
# ------------------------------------------------------------

emissao_estados['Estado'] = emissao_estados['Estado'].str.strip().str.upper()
populacao_estados['UF'] = populacao_estados['UF'].str.strip().str.upper()
# .str.strip() → remove espaços extras
# .str.upper() → converte para maiúsculas — garante que 'sp' e 'SP' sejam tratados como iguais

# ---------------------------------------------------------------

dados_agrupados = pd.merge(
    emissao_estados,        # Tabela da esquerda
    populacao_estados,      # Tabela da direita
    left_on='Estado',       # Coluna da tabela da esquerda usada para casar as linhas
    right_on='UF'           # Coluna da tabela da direita usada para casar as linhas
)
# As linhas são unidas quando Estado == UF — equivale a um JOIN do SQL

# ------------------------------------------------------------
# VISUALIZAÇÃO DO GRÁFICO
# ------------------------------------------------------------

dados_agrupados = dados_agrupados.assign(
    emissao_per_capita=dados_agrupados['Emissões'] / dados_agrupados['populacao']  # Emissão dividida pela população
).sort_values('emissao_per_capita', ascending=False)                                 # Ordena do maior para o menor

# ---------------------------------------------------------------

fig1 = px.bar(
    data_frame=dados_agrupados,     # DataFrame com os dados
    x='Estado',                     # Coluna usada no eixo horizontal
    y='emissao_per_capita'          # Coluna usada no eixo vertical (altura das barras)
)
fig1.show()  # Abre o gráfico interativo no navegador

# ---------------------------------------------------------------

fig = px.scatter(
    data_frame=dados_agrupados,
    x='populacao',          # Posição horizontal de cada ponto
    y='Emissões',           # Posição vertical de cada ponto
    text='Estado',          # Exibe a sigla do estado ao lado de cada ponto
    size='emissao_per_capita'  # O tamanho do ponto varia conforme a emissão per capita
)
fig.show()

