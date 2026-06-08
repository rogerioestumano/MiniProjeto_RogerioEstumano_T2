# Mini-Projeto: Visualização de Dados e Business Intelligence
**Aluno:** Rogério Estumano  
**Turma:** T2  
**Instituição:** SCTEC  

---

## 1. Como Executar o Projeto

Para rodar a análise e ver os resultados dos tratamentos de dados e das estatísticas, siga os passos abaixo:

1. Certifique-se de que o arquivo `Base Varejo.csv` está na mesma pasta que o script do código.
2. Abra a pasta do projeto no VS Code.
3. Abra o arquivo principal do script (`Miniprojeto_RogerioEstumano_T2.py`).
4. Clique no botão de "Play" no canto superior direito do VS Code ou execute o comando abaixo no terminal:
```bash
   python Miniprojeto_RogerioEstumano_T2.py

## 2. Reflexão Teórica: O Processo de ETL e a Qualidade dos Dados
No desenvolvimento deste projeto, ficou muito claro como o processo de ETL (Extração, Transformação e Carga) é a base de qualquer entrega séria em Business Intelligence (BI). Não adianta ter painéis bonitos ou dashboards cheios de gráficos se a base de dados estiver poluída ou inconsistente.

Extração (Extract): Foi a primeira fase, onde buscamos os dados brutos. Como exigido no projeto, fizemos isso usando o csv.DictReader para ler o arquivo de forma estruturada e nativa, garantindo que o separador de ponto e vírgula (;) dividisse as informações corretamente antes de passar para a memória.

Transformação (Transform): Esta foi a etapa mais trabalhosa e crítica. É aqui que aplicamos as regras de negócio para salvar a qualidade da base. Criamos uma lógica condicional para que nenhuma categoria ficasse vazia, preenchendo com "Sem Categoria". Também tratamos as dimensões físicas dos nomes de produtos para não perder linhas inteiras de vendas e alteramos o tipo de texto da data para o formato real de datetime.

Carga (Load): Consistiu em organizar esse DataFrame limpo e higienizado dentro do Pandas para que estivesse pronto para o consumo, permitindo calcular as estatísticas reais sem distorções causadas por nulos ou duplicatas.

A qualidade dos dados dita se uma empresa vai tomar a decisão certa ou errada. Se não tivéssemos removido as compras duplicadas ou tratado os valores nulos, os indicadores de faturamento e volume estariam inflados, gerando relatórios falsos para a diretoria.

## 3. Conclusões e Insights da Análise
Após rodar o script de tratamento e analisar os agrupamentos gerados no terminal, cheguei a estes principais pontos:

Perfil Familiar dos Clientes: A análise descritiva da coluna de número de filhos (CL_FHL) revelou a média e a mediana do público-alvo, mostrando que a maior parte dos clientes possui um perfil familiar específico, o que ajuda o time de marketing a direcionar campanhas de produtos infantis ou familiares.

Volume por Gênero: O primeiro agrupamento realizado mostrou qual gênero consome mais em quantidade de registros na loja, permitindo identificar o público mais ativo na base.

Impacto das Categorias Corrigidas: O segundo agrupamento trouxe à tona o volume de vendas por categoria de produto (PR_CAT). Foi possível perceber que a correção das categorias vazias para "Sem Categoria" evitou o descarte de milhares de registros de vendas que ficariam invisíveis nos relatórios.

Problemas Remanescentes na Base: Mesmo após a limpeza básica, a base ainda apresenta pontos de atenção, como a presença de colunas de segmentação (CL_SEG) ou estado civil (CL_EC) que possuem códigos de texto que precisariam de um dicionário de dados da empresa para uma compreensão mais profunda em análises futures.