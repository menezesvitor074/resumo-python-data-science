

import pandas as pd   # pandas → biblioteca para trabalhar com tabelas de dados (DataFrames)
import json           # json → biblioteca nativa do Python para ler arquivos no formato JSON
import numpy as np    # numpy → biblioteca de cálculos matemáticos; usamos ela para np.ceil()
import matplotlib.pyplot as plt  # matplotlib → biblioteca para criar gráficos
import seaborn as sns             # seaborn → biblioteca de gráficos estatísticos (usa o matplotlib por baixo)


# ╔══════════════════════════════════════════════════════════════╗
# ║         AULA 01 — CARREGAMENTO E NORMALIZAÇÃO DO JSON        ║
# ╚══════════════════════════════════════════════════════════════╝

# ------------------------------------------------------------
# O QUE É UM ARQUIVO JSON?
# ------------------------------------------------------------
# JSON (JavaScript Object Notation) é um formato de arquivo que organiza
# dados em pares de "chave: valor", parecido com um dicionário Python.
# Exemplo de JSON simples:
#   {"nome": "João", "idade": 30, "ativo": true}
#
# Um JSON pode ter estruturas ANINHADAS (um dicionário dentro de outro):
#   {"cliente": {"nome": "João", "cidade": "SP"}, "contrato": "mensal"}
# Isso é muito comum em dados reais e precisa ser "desmontado" para virar tabela.
# ------------------------------------------------------------

# pd.read_json() → lê um arquivo JSON e transforma diretamente em um DataFrame
# (uma tabela com linhas e colunas, como uma planilha Excel dentro do Python)
#
# r'...' → "raw string": o 'r' na frente avisa ao Python para NÃO interpretar
# as barras invertidas (\) como caracteres especiais.
# Sem o 'r', o Python tentaria ler '\U', '\A' etc. como símbolos especiais e daria erro.
# Com o 'r', o caminho é lido exatamente como está escrito.
dados_churn = pd.read_json(r'C:\Users\menez\OneDrive\Área de Trabalho\VITOR PYTHON\AULAS E TESTES PYTHON\08 - PYTHON PARA DADOS - PANDAS LIMPEZA E TRATAMENTO DE DADOS\dataset-telecon.json')


# ------------------------------------------------------------
# POR QUE LER O JSON COM json.load() SE JÁ USAMOS pd.read_json()?
# ------------------------------------------------------------
# pd.read_json() transforma o JSON diretamente em DataFrame, mas quando o JSON
# tem estruturas aninhadas (dicionários dentro de colunas), o pandas não abre
# automaticamente esses sub-dicionários em novas colunas.
#
# Lendo com json.load() primeiro, mantemos o JSON como um objeto Python puro
# (lista de dicionários), e depois conseguimos usar pd.json_normalize() para
# "achatar" toda a estrutura aninhada de uma vez antes de virar DataFrame.
# ------------------------------------------------------------

# open("arquivo") → abre o arquivo para leitura
# with ... as f   → garante que o arquivo será fechado automaticamente ao terminar,
#                   mesmo que aconteça algum erro no meio do processo
# json.load(f)    → lê o conteúdo do arquivo aberto e converte para objeto Python
#                   (geralmente uma lista de dicionários, um por cliente, por exemplo)
with open("dataset-telecon.json") as f:
    json_bruto = json.load(f)


# pd.json_normalize() → "achata" (normaliza) um JSON com estruturas aninhadas,
# transformando cada chave aninhada em uma coluna separada no DataFrame.
#
# Como funciona o "achatar":
#   JSON aninhado:           {"conta": {"tipo": "mensal", "valor": 50}}
#   Depois de normalizar:    coluna "conta.tipo" = "mensal"
#                            coluna "conta.valor" = 50
#
# O ponto "." é o separador padrão entre os níveis (pode ser trocado com sep='_')
# Aplicando no json_bruto (objeto Python puro), toda a estrutura é expandida de uma vez.
dados_normalizados = pd.json_normalize(json_bruto)

# ╔══════════════════════════════════════════════════════════════╗
# RESUMO 01
# pd.read_json()      → lê JSON diretamente como DataFrame
# json.load()         → lê JSON como objeto Python puro (lista/dicionário)
# pd.json_normalize() → abre estruturas aninhadas em colunas separadas
# r'caminho'          → raw string: evita erros com \ no caminho do Windows
# with open() as f    → abre e fecha o arquivo automaticamente
# ╚══════════════════════════════════════════════════════════════╝


# ╔══════════════════════════════════════════════════════════════╗
# ║         AULA 02 — TRANSFORMAÇÃO INICIAL DOS DADOS            ║
# ╚══════════════════════════════════════════════════════════════╝

# ------------------------------------------------------------
# POR QUE CONVERTER A COLUNA PARA NÚMERO?
# ------------------------------------------------------------
# Quando o pandas lê um JSON, ele nem sempre consegue identificar
# corretamente o tipo de cada coluna. Valores como "150.5" podem
# ser lidos como texto (string) em vez de número.
# Operações matemáticas em texto não funcionam: "10" + "5" = "105" (concatenação),
# não 15 (soma). Por isso precisamos garantir o tipo correto.
# Além disso, a coluna pode conter espaços em branco (" ") onde deveria haver
# um número, o que também precisa ser tratado.
# ------------------------------------------------------------

# pd.to_numeric() → tenta converter cada valor da coluna para número
# errors='coerce' → se encontrar algo que não consegue converter (ex: " " ou "abc"),
#                   substitui por NaN (Not a Number = valor ausente) em vez de dar erro
#                   Sem errors='coerce', o Python simplesmente travaria com um erro.
dados_normalizados['conta.cobranca.Total'] = pd.to_numeric(
    dados_normalizados['conta.cobranca.Total'], errors='coerce'
)


# ------------------------------------------------------------
# O QUE É NaN?
# ------------------------------------------------------------
# NaN (Not a Number) é o valor que o pandas usa para representar
# dados ausentes ou inválidos. É diferente de zero: zero é um valor,
# NaN significa "não sabemos qual é o valor aqui".
# Pense como uma célula vazia numa planilha Excel.
# ------------------------------------------------------------

# .isna() → cria uma lista de True/False (uma por linha):
#           True  → a célula está vazia (NaN)
#           False → a célula tem um valor
#
# .index[condição] → pega os NÚMEROS DAS LINHAS onde a condição é True
# Ou seja: idx guarda a lista de posições onde 'Total' está vazio
idx = dados_normalizados['conta.cobranca.Total'].isna().index[
    dados_normalizados['conta.cobranca.Total'].isna()
]

# .loc[idx, 'coluna'] → acessa exatamente as linhas guardadas em idx
# Estamos ESCREVENDO um valor nessas linhas:
#   mensal × 24 → estimativa do Total para contratos de 2 anos (24 meses)
# A lógica: se não sabemos o total acumulado do cliente, estimamos como
# se ele pagasse o valor mensal por 24 meses seguidos.
dados_normalizados.loc[idx, 'conta.cobranca.Total'] = (
    dados_normalizados.loc[idx, 'conta.cobranca.mensal'] * 24
)

# Da mesma forma, se o 'Total' estava vazio, provavelmente o tempo de serviço
# também era desconhecido — preenchemos com 24 meses (duração padrão estimada)
dados_normalizados.loc[idx, 'cliente.tempo_servico'] = 24


# .astype(float) → força a coluna inteira para o tipo decimal (float)
# Por quê fazer isso depois do .loc[]?
# Quando o pandas preenche NaN com valores calculados usando .loc[],
# ele pode manter o tipo da coluna como 'object' (texto genérico) em vez de float.
# Essa linha garante que a coluna seja tratada como número decimal de verdade.
dados_normalizados['conta.cobranca.Total'] = dados_normalizados['conta.cobranca.Total'].astype(float)


# ------------------------------------------------------------
# STRINGS VAZIAS vs. NaN: SÃO COISAS DIFERENTES
# ------------------------------------------------------------
# NaN  → ausência de valor (célula vazia de verdade); o pandas reconhece como nulo
# ""   → string vazia (a célula TEM um conteúdo, mas esse conteúdo é "" — nada)
# O pandas NÃO reconhece "" como nulo, então precisa ser tratado separadamente.
# ------------------------------------------------------------

# != '' → "diferente de string vazia"
# Filtra o DataFrame mantendo apenas as linhas onde 'Churn' NÃO é string vazia.
# .copy() → cria uma cópia independente do resultado do filtro.
#           Sem o .copy(), o pandas emite um aviso (SettingWithCopyWarning)
#           porque modificar um "pedaço" de outro DataFrame pode causar
#           comportamentos inesperados. Com .copy(), trabalhamos numa cópia segura.
dados_sem_vazio = dados_normalizados[dados_normalizados['Churn'] != ''].copy()

# .reset_index(drop=True, inplace=True) → reorganiza a numeração das linhas
# Por quê? Quando removemos linhas, os índices ficam com "buracos":
#   antes: 0, 1, 2, 4, 5, 7 ...  (os índices 3 e 6 foram removidos)
#   depois: 0, 1, 2, 3, 4, 5 ... (numeração contínua e limpa)
# drop=True    → descarta o índice antigo (não cria uma coluna nova com ele)
# inplace=True → aplica a mudança direto no DataFrame sem precisar reatribuir
dados_sem_vazio.reset_index(drop=True, inplace=True)

# ╔══════════════════════════════════════════════════════════════╗
# RESUMO 02
# pd.to_numeric(errors='coerce') → converte para número; erros viram NaN
# NaN                            → valor ausente (diferente de zero ou "")
# .isna()                        → identifica onde há NaN (True/False por linha)
# .loc[idx, coluna]              → acessa e escreve em linhas específicas
# .astype(float)                 → garante tipo decimal após preenchimento
# != '' + .copy()                → remove strings vazias com segurança
# .reset_index(drop=True)        → reorganiza índices após remoção de linhas
# ╚══════════════════════════════════════════════════════════════╝


# ╔══════════════════════════════════════════════════════════════╗
# ║         AULA 03 — DADOS DUPLICADOS E NULOS                   ║
# ╚══════════════════════════════════════════════════════════════╝

# ------------------------------------------------------------
# O QUE SÃO LINHAS DUPLICADAS E POR QUE REMOVÊ-LAS?
# ------------------------------------------------------------
# Uma linha duplicada é quando o mesmo registro aparece mais de uma vez
# na tabela — como se você tivesse cadastrado o mesmo cliente duas vezes.
# Isso distorce análises: médias ficam erradas, contagens infladas, etc.
# ------------------------------------------------------------

# .duplicated() → retorna True para cada linha que já apareceu antes no DataFrame
# (a primeira ocorrência é False; as repetições são True)
# Salvamos o filtro antes de remover para poder visualizar as duplicatas se quisermos
filtro_duplicadas = dados_sem_vazio.duplicated()

# .drop_duplicates() → remove todas as linhas marcadas como duplicata,
# mantendo apenas a primeira vez que cada linha aparece
# inplace=True → modifica o DataFrame diretamente, sem precisar criar um novo
dados_sem_vazio.drop_duplicates(inplace=True)


# Guardamos o filtro das linhas onde 'tempo_servico' é NaN (para referência futura)
filtro = dados_sem_vazio['cliente.tempo_servico'].isna()

# .fillna(valor) → substitui todos os NaN de uma coluna pelo valor fornecido
# Aqui o valor não é fixo — é calculado linha a linha:
#
#   Total ÷ mensal → estima quantos meses o cliente ficou no serviço
#   Exemplo: Total = R$300, mensal = R$60 → 300 ÷ 60 = 5 meses
#
# np.ceil() → arredonda para CIMA (a função "teto" matemática)
#   Por quê arredondar para cima? Porque não existe "4,3 meses" de serviço.
#   Qualquer fração de mês já conta como um mês inteiro.
#   Exemplos: np.ceil(4.1) = 5.0  |  np.ceil(5.0) = 5.0  |  np.ceil(3.9) = 4.0
#
# O .fillna() é inteligente: só substitui onde há NaN, mantendo os demais valores intactos.
dados_sem_vazio['cliente.tempo_servico'] = dados_sem_vazio[
    'cliente.tempo_servico'
].fillna(
    np.ceil(
        dados_sem_vazio['conta.cobranca.Total'] /
        dados_sem_vazio['conta.cobranca.mensal']
    )
)


# ------------------------------------------------------------
# POR QUE REMOVER APENAS ALGUMAS COLUNAS COM NULO (E NÃO TODAS)?
# ------------------------------------------------------------
# Nem todo NaN merece a remoção da linha. Às vezes faz mais sentido
# preencher (como fizemos com tempo_servico). Mas para certas colunas
# CATEGÓRICAS importantes (como tipo de contrato e forma de pagamento),
# não temos como estimar o valor correto — e uma linha sem essa informação
# pode prejudicar análises. Nesses casos, o mais seguro é remover a linha.
# ------------------------------------------------------------

# Lista das colunas que NÃO podem ter NaN (essenciais para a análise)
colunas_dropar = ['conta.contrato', 'conta.faturamente_eletronico', 'conta.metodo_pagamento']

# .dropna(subset=[...]) → remove apenas as linhas que têm NaN
# nas colunas listadas em subset.
# Se uma linha tiver NaN em OUTRA coluna (que não está na lista), ela é mantida.
# .copy() → cria cópia segura para evitar avisos ao modificar depois
df_sem_nulo = dados_sem_vazio.dropna(subset=colunas_dropar).copy()
df_sem_nulo.reset_index(drop=True, inplace=True)

# ╔══════════════════════════════════════════════════════════════╗
# RESUMO 03
# .duplicated()        → marca linhas repetidas como True
# .drop_duplicates()   → remove as duplicatas, mantém a primeira ocorrência
# .fillna(cálculo)     → substitui NaN por um valor calculado linha a linha
# np.ceil()            → arredonda para CIMA (teto matemático)
# .dropna(subset=[])   → remove linhas com NaN só nas colunas especificadas
# .any(axis=1)         → True se QUALQUER coluna daquela linha tiver NaN
# ╚══════════════════════════════════════════════════════════════╝


# ╔══════════════════════════════════════════════════════════════╗
# ║         AULA 04 — IDENTIFICAÇÃO E TRATAMENTO DE OUTLIERS     ║
# ╚══════════════════════════════════════════════════════════════╝

# ------------------------------------------------------------
# O QUE SÃO OUTLIERS E POR QUE TRATÁ-LOS?
# ------------------------------------------------------------
# Outliers são valores extremos que fogem muito do padrão do restante dos dados.
# Exemplo: numa coluna de "tempo de serviço" onde a maioria dos clientes ficou
# entre 1 e 60 meses, um valor de 500 meses provavelmente é um erro de digitação.
# Outliers distorcem médias, gráficos e modelos de Machine Learning.
#
# MÉTODO IQR (Intervalo Interquartil):
# Divide os dados em 4 partes iguais (quartis). O IQR é a distância entre
# o 1º quartil (Q1, 25% dos dados) e o 3º quartil (Q3, 75% dos dados).
# Tudo que estiver muito além desse intervalo é considerado outlier.
# ------------------------------------------------------------

# .quantile(0.25) → Q1: o valor abaixo do qual estão 25% dos dados
# .quantile(0.75) → Q3: o valor abaixo do qual estão 75% dos dados
Q1 = df_sem_nulo['cliente.tempo_servico'].quantile(.25)
Q3 = df_sem_nulo['cliente.tempo_servico'].quantile(.75)

# IQR = Q3 - Q1 → representa onde estão os 50% centrais dos dados
# É uma medida de espalhamento que não é afetada pelos extremos (ao contrário da média)
IQR = Q3 - Q1

# Fórmula padrão do método IQR para definir os limites:
# Tudo abaixo do limite_inferior ou acima do limite_superior é considerado outlier
# O fator 1.5 é uma convenção estatística amplamente usada (criada por John Tukey)
limite_inferior = Q1 - 1.5 * IQR
limite_superior = Q3 + 1.5 * IQR

# Cria uma Series booleana marcando onde estão os outliers:
# True  → o valor está FORA dos limites (é outlier)
# False → o valor está dentro do intervalo aceitável
# | → operador lógico "ou": True se o valor for menor que o mínimo OU maior que o máximo
outliers_index = (
    (df_sem_nulo['cliente.tempo_servico'] < limite_inferior) |
    (df_sem_nulo['cliente.tempo_servico'] > limite_superior)
)

# .copy() → criamos uma cópia para não alterar o df_sem_nulo original
# (boa prática: guardar o DataFrame limpo original caso precise comparar depois)
df_sem_out = df_sem_nulo.copy()

# Para os outliers, tentamos CORRIGIR antes de simplesmente deletar:
# Substituímos o valor suspeito por uma estimativa calculada (Total ÷ mensal)
# A lógica é a mesma usada nas aulas anteriores para preencher NaN
df_sem_out.loc[outliers_index, 'cliente.tempo_servico'] = np.ceil(
    df_sem_out.loc[outliers_index, 'conta.cobranca.Total'] /
    df_sem_out.loc[outliers_index, 'conta.cobranca.mensal']
)

# ------------------------------------------------------------
# POR QUE FAZER UMA 2ª RODADA DE VERIFICAÇÃO?
# ------------------------------------------------------------
# Depois de substituir os outliers, os quartis e o IQR mudam
# (porque os dados mudaram). Alguns valores que foram "corrigidos"
# podem ainda estar fora dos novos limites. Precisamos verificar de novo.
# ------------------------------------------------------------

# Recalculamos tudo com o DataFrame já corrigido
Q1 = df_sem_out['cliente.tempo_servico'].quantile(.25)
Q3 = df_sem_out['cliente.tempo_servico'].quantile(.75)
IQR = Q3 - Q1
limite_inferior = Q1 - 1.5 * IQR
limite_superior = Q3 + 1.5 * IQR

outliers_index = (
    (df_sem_out['cliente.tempo_servico'] < limite_inferior) |
    (df_sem_out['cliente.tempo_servico'] > limite_superior)
)

# ~ → operador de negação: inverte todos os True para False e vice-versa
# df_sem_out[~outliers_index] → mantém apenas as linhas onde outliers_index é FALSE
# Ou seja: mantém os dados normais e descarta os outliers que não foram corrigidos
df_sem_out = df_sem_out[~outliers_index]
df_sem_out.reset_index(drop=True, inplace=True)

# sns.boxplot() → gráfico de caixa: visualiza a distribuição dos dados
# A "caixa" do gráfico representa o IQR (Q1 até Q3)
# A linha no meio é a mediana (Q2)
# Os "bigodes" se estendem até os limites; pontos além deles são outliers
# sns.boxplot(x=df_sem_out['cliente.tempo_servico']); plt.show()

# ╔══════════════════════════════════════════════════════════════╗
# RESUMO 04
# .quantile(0.25/0.75) → calcula Q1 e Q3
# IQR = Q3 - Q1        → intervalo dos 50% centrais dos dados
# limites              → Q1 - 1.5×IQR  e  Q3 + 1.5×IQR
# |                    → operador "ou" para combinar duas condições booleanas
# .loc[bool, col]      → acessa e corrige os valores outliers
# ~bool                → negação: seleciona o oposto da condição
# 2ª rodada            → recalcular após substituição para pegar residuais
# sns.boxplot()        → visualiza distribuição e outliers como pontos isolados
# ╚══════════════════════════════════════════════════════════════╝


# ╔══════════════════════════════════════════════════════════════╗
# ║         AULA 05 — VARIÁVEIS CATEGÓRICAS                      ║
# ╚══════════════════════════════════════════════════════════════╝

# ------------------------------------------------------------
# O QUE SÃO VARIÁVEIS CATEGÓRICAS E POR QUE TRANSFORMÁ-LAS?
# ------------------------------------------------------------
# Variáveis categóricas são colunas com valores de texto que representam
# categorias: "sim"/"nao", "masculino"/"feminino", "mensal"/"anual", etc.
# Algoritmos de Machine Learning trabalham com NÚMEROS, não com texto.
# Por isso precisamos converter essas categorias para representações numéricas.
#
# Existem dois métodos principais:
#
# 1. MAPEAMENTO BINÁRIO → para colunas com exatamente 2 categorias
#    "sim" → 1  |  "nao" → 0
#    Resultado: uma única coluna numérica (0 ou 1)
#
# 2. ONE HOT ENCODING (get_dummies) → para colunas com 3 ou mais categorias
#    "mensal", "anual", "bianual" → 3 colunas novas, cada uma com 0 ou 1
#    O modelo consegue tratar cada categoria independentemente,
#    sem criar uma ordem falsa entre elas (como 1 < 2 < 3 criaria).
# ------------------------------------------------------------

# .drop(axis=1) → remove uma COLUNA do DataFrame
# axis=1 → indica que estamos no eixo das colunas (axis=0 seria o eixo das linhas)
# Removemos 'id_cliente' porque é um número de identificação único por cliente
# — não tem relação com o comportamento de churn e só atrapalharia o modelo
df_sem_id = df_sem_out.drop('id_cliente', axis=1).copy()


# Dicionário de mapeamento: chave = texto original, valor = número substituto
# Todas as colunas listadas em 'colunas' usam exatamente esses valores de texto,
# então um único dicionário consegue tratar todas elas de uma vez
mapeamento = {
    'nao': 0,       # "nao" em qualquer coluna vira 0
    'sim': 1,       # "sim" em qualquer coluna vira 1
    'masculino': 0, # gênero masculino → 0
    'feminino': 1   # gênero feminino  → 1
}

# Colunas que têm exatamente os valores do dicionário acima (duas categorias)
# Não incluímos colunas como 'conta.contrato' porque ela tem 3 valores —
# essas serão tratadas pelo get_dummies logo abaixo
colunas = [
    'telefone.servico_telefone',
    'Churn',
    'cliente.parceiro',
    'cliente.dependentes',
    'conta.faturamente_eletronico',
    'cliente.genero'
]

# .replace(dicionário) → percorre cada célula das colunas listadas
# e substitui o texto pelo número correspondente no dicionário.
# Valores que não estão no dicionário são mantidos como estão.
df_sem_id[colunas] = df_sem_id[colunas].replace(mapeamento)


# pd.get_dummies() → aplica o ONE HOT ENCODING no DataFrame inteiro:
# → colunas numéricas: são mantidas sem alteração
# → colunas de texto restantes: cada valor único vira uma coluna nova com 0 ou 1
#
# Exemplo visual do que acontece com a coluna 'conta.contrato':
#
#   ANTES:                      DEPOIS:
#   conta.contrato              conta.contrato_mensal  conta.contrato_anual  conta.contrato_bianual
#   "mensal"          →         1                      0                     0
#   "anual"           →         0                      1                     0
#   "bianual"         →         0                      0                     1
#
# dtype=int → os valores das colunas novas serão 0 e 1 (inteiros),
#             não True e False (booleanos) — mais limpo para trabalhar com ML
df_dummies = pd.get_dummies(df_sem_id, dtype=int).copy()

# ╔══════════════════════════════════════════════════════════════╗
# RESUMO 05
# .drop(axis=1)        → remove uma coluna do DataFrame
# .replace(dict)       → substitui texto por número via dicionário (mapeamento binário)
# pd.get_dummies()     → One Hot Encoding: cada categoria vira uma coluna binária
# dtype=int            → garante 0/1 nos dummies em vez de True/False
# Mapeamento binário   → para colunas com 2 categorias (sim/nao, etc.)
# One Hot Encoding     → para colunas com 3+ categorias (mensal/anual/bianual, etc.)
# ╚══════════════════════════════════════════════════════════════╝