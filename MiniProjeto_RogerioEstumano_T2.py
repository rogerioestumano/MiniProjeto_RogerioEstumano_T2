import csv
import pandas as pd

print("--- ANALISE EXPLORATORIA DA BASE DE VAREJO ---")

nome_do_arquivo = 'Base Varejo.csv'
dados_lista = []

# Abrindo o arquivo de forma nativa como manda o criterio do projeto
with open(nome_do_arquivo, mode='r', encoding='utf-8') as arquivo:
    leitor_csv = csv.DictReader(arquivo, delimiter=';')
    for linha in leitor_csv:
        dados_lista.append(linha)

# Jogando os dados para o dataframe do pandas
tabela_varejo = pd.DataFrame(dados_lista)

# ---- ETAPA OBRIGATORIA: MOSTRAR DETALHES DA BASE BRUTA ----
print("\n[INFO] Detalhes da base que foi carregada:")
print("Total de linhas na base bruta:", len(tabela_varejo))
print("\n[INFO] Colunas e tipos de dados iniciais:")
print(tabela_varejo.dtypes)

# ---- ETAPA OBRIGATORIA: REPORTAR PROBLEMAS BASICOS ----
print("\n[INFO] Verificando problemas na base (Linhas em branco por coluna):")
# Como veio do CSV via DictReader, os espacos vazios aparecem como string vazia
linhas_vazias = (tabela_varejo == '').sum()
print(linhas_vazias)

# Filtrando as colunas que importam para tirar as colunas extras criadas pelo ponto e virgula
colunas_importantes = ['DATA', 'CO_ID', 'CL_ID', 'CL_GENERO', 'CL_EC', 'CL_FHL', 'CL_SEG', 'PR_ID', 'PR_CAT', 'PR_NOME']
tabela_varejo = tabela_varejo[colunas_importantes]


# ---- LIMPEZA DE DADOS E REGRAS DE NEGOCIO ----
print("\n--- INICIANDO A LIMPEZA DA BASE ---")

# Criando a funcao com if/else para ajustar as categorias vazias
def corrigir_categoria(categoria_atual):
    if categoria_atual == "" or categoria_atual is None:
        return "Sem Categoria"
    else:
        return categoria_atual

# Rodando a funcao na coluna de categorias
tabela_varejo['PR_CAT'] = tabela_varejo['PR_CAT'].apply(corrigir_categoria)
print("- Categorias vazias preenchidas com 'Sem Categoria'.")

# Tratando os nulos do nome do produto para manter o historico da linha de venda
tabela_varejo['PR_NOME'] = tabela_varejo['PR_NOME'].replace("", "Produto Nao Especificado")
print("- Nomes de produtos nulos corrigidos.")

# Convertendo o texto de DATA para datetime real
tabela_varejo['DATA'] = pd.to_datetime(tabela_varejo['DATA'], errors='coerce')
print("- Coluna de datas convertida para datetime.")

# Validando o identificador tirando linhas duplicadas da tabela
total_linhas_antes = len(tabela_varejo)
tabela_varejo = tabela_varejo.drop_duplicates()
total_linhas_depois = len(tabela_varejo)
print(f"- Removidas {total_linhas_antes - total_linhas_depois} compras duplicadas.")


# ---- CALCULOS ESTATISTICOS ----
print("\n--- ESTATISTICAS DA COLUNA DE FILHOS ---")

# Mudando a coluna para numerico para fazer as contas
tabela_varejo['CL_FHL'] = pd.to_numeric(tabela_varejo['CL_FHL'], errors='coerce')

# Exibindo exatamente os 7 parametros solicitados na planilha de avaliacao
print("Media de filhos dos clientes:", tabela_varejo['CL_FHL'].mean())
print("Mediana de filhos dos clientes:", tabela_varejo['CL_FHL'].median())
print("Desvio padrao da coluna:", tabela_varejo['CL_FHL'].std())
print("Moda da coluna de filhos:", tabela_varejo['CL_FHL'].mode()[0])
print("Valor maximo encontrado:", tabela_varejo['CL_FHL'].max())
print("Valor minimo encontrado:", tabela_varejo['CL_FHL'].min())
print("Contagem de registros preenchidos:", tabela_varejo['CL_FHL'].count())


# ---- AGRUPAMENTOS PARA O RELATORIO ----
print("\n--- VISÕES DOS AGRUPAMENTOS ---")

# Agrupamento 1: Compras separadas por genero dos clientes
print("\nVolume de compras por Genero:")
compras_por_genero = tabela_varejo.groupby('CL_GENERO')['CO_ID'].count()
print(compras_por_genero)

# Agrupamento 2: Vendas separadas por categoria de produto
print("\nVolume de vendas por Categoria de Produto:")
vendas_por_categoria = tabela_varejo.groupby('PR_CAT')['CO_ID'].count()
print(vendas_por_categoria)

print("\n--- SCRIPT EXECUTADO COMPLETO ---")