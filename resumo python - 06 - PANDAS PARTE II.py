




import pandas as pd

# URL do arquivo CSV hospedado no GitHub
url = 'https://raw.githubusercontent.com/alura-cursos/pandas-conhecendo-a-biblioteca/main/base-de-dados/aluguel.csv'

# Lê o arquivo CSV e transforma em DataFrame
dados = pd.read_csv(url, sep=';')
# pd.read_csv() lê arquivos CSV e cria uma tabela (DataFrame)
# sep=';' informa que o separador das colunas é ponto e vírgula

# Cria coluna com custo mensal total
dados['Valor por mês'] = dados['Valor'] + dados['Condominio']
# Soma aluguel + condomínio para mostrar gasto mensal total

# Cria coluna com custo anual total
dados['Valor por ano'] = (dados['Valor por mês'] * 12) + dados['IPTU']
# Multiplica valor mensal por 12 meses e soma IPTU anual

# Cria coluna de descrição do imóvel
dados['Descrição'] = (
    dados['Tipo'] + ' em ' +
    dados['Bairro'] + ' com total de quartos ' +
    dados['Quartos'].astype(str) +
    ' e total de vagas ' +
    dados['Vagas'].astype(str)
)
# astype(str) converte números para texto
# usado para juntar quartos e vagas com frases

# Cria coluna informando se possui suíte
dados['Possui suíte'] = dados['Suites'].apply(
    lambda x: 'Sim' if x > 0 else 'Não'
)
# apply() aplica função em cada linha da coluna
# lambda cria função rápida
# Se Suites for maior que zero = Sim

# Mostra primeiras linhas
print(dados.head())

# Salva arquivo CSV
dados.to_csv('dados_completos.csv', index=False, sep=',')
# index=False evita salvar números das linhas

# Salva arquivo Excel
dados.to_excel('dados_completos.xlsx', index=False)

#######################################################################
# Aula 04 - Manipulando os dados
# Nessa aula, você aprendeu a:
#
# Gerar colunas numéricas
# Inserir colunas categóricas
# Definir colunas binárias
# Realizar operações entre colunas
# Utilizar apply()
# Criar funções lambda
#######################################################################





