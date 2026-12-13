# Guia rápido — seleção de consultas e fontes no Databricks Genie Code

Este documento complementa o [guia de implantação para outras pessoas](guia_databricks_para_outras_pessoas.md). Seu foco é a seleção de grupos de consultas e das fontes bibliográficas utilizadas em cada execução.

## 1. Configuração da seleção

O arquivo de controle é `config/selecao.yaml`. Ele possui três modos para as consultas:

| Modo | Comportamento |
|---|---|
| `todas_da_pasta` | Carrega todos os arquivos YAML da pasta indicada, em ordem alfabética |
| `arquivos_selecionados` | Carrega somente os arquivos nomeados em `arquivos_selecionados` |
| `arquivo_unico` | Carrega um único arquivo de consulta |

Exemplo para carregar todos os grupos temáticos:

~~~yaml
execucao:
  consultas:
    modo: "todas_da_pasta"
    pasta: "config/consultas"
    incluir_subpastas: false
    arquivos_selecionados: []
    arquivo_unico: "config/consultas.yaml"
~~~

Exemplo para carregar somente alguns grupos:

~~~yaml
execucao:
  consultas:
    modo: "arquivos_selecionados"
    pasta: "config/consultas"
    incluir_subpastas: false
    arquivos_selecionados:
      - "01_tar_e_aprendizagem.yaml"
      - "04_letramento_em_ia.yaml"
~~~

Para criar outro grupo, adicione um arquivo YAML à pasta. Cada arquivo deve conter `consultas:`, identificadores únicos, o campo `expressao_logica` e os termos adaptados aos conectores disponíveis.

## 2. Seleção das fontes bibliográficas

O mesmo arquivo controla as fontes:

~~~yaml
execucao:
  fontes:
    modo: "selecionadas"
    selecionadas:
      - "openalex"
      - "eric"
~~~

Para usar todas as fontes com conector direto que estiverem habilitadas em `config/fontes.yaml`:

~~~yaml
execucao:
  fontes:
    modo: "todas_habilitadas"
    selecionadas: []
~~~

Nesta versão, os conectores de busca direta homologados são OpenAlex e ERIC. Crossref é utilizado para consulta pontual por DOI, como enriquecimento. Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES são fontes de importação RIS/CSV até que os respectivos conectores diretos sejam validados.

## 3. Executar pela linha de comando

Validar:

~~~bash
megazord validar --selecao config/selecao.yaml --fontes-config config/fontes.yaml
~~~

Todos os arquivos da pasta, nas duas fontes automáticas:

~~~bash
megazord buscar --selecao config/selecao.yaml --pasta-consultas config/consultas --todos-consultas-da-pasta --fontes openalex,eric --limite 20
~~~

Somente dois grupos e apenas ERIC:

~~~bash
megazord buscar --selecao config/selecao.yaml --pasta-consultas config/consultas --arquivos-consulta 01_tar_e_aprendizagem.yaml,04_letramento_em_ia.yaml --fontes eric --limite 20
~~~

Todas as fontes automáticas habilitadas:

~~~bash
megazord buscar --todas-fontes-habilitadas --limite 20
~~~

Quando `--limite` não for informado, o programa utiliza `limite_por_consulta_fonte` de `selecao.yaml`.

## 4. Pedidos para o Genie Code

**Executar todos os grupos de uma pasta**

> Leia AGENTS.md e config/selecao.yaml. Configure o modo para todas_da_pasta, pasta config/consultas, sem incluir subpastas. Utilize somente OpenAlex e ERIC. Antes da busca, liste os arquivos e as fontes que serão utilizadas e valide a configuração. Não inicie a coleta antes de apresentar esse plano.

**Executar arquivos escolhidos**

> Configure o Megazord para executar somente 01_tar_e_aprendizagem.yaml e 04_letramento_em_ia.yaml, na pasta config/consultas. Utilize apenas ERIC. Não modifique as strings das consultas. Valide e apresente a configuração final.

**Importar resultados de outras bases**

> Prepare a importação das exportações RIS da Scopus e Web of Science. Registre a fonte de origem, preserve os arquivos originais e integre os metadados ao esquema bibliográfico. Não tente acessar essas plataformas por raspagem.

**Adicionar um novo grupo de consulta**

> Crie um novo arquivo YAML em config/consultas para o eixo que vou informar. Use identificadores únicos, consultas em português e inglês e campos compatíveis com os conectores implementados. Não altere as consultas existentes. Mostre as strings propostas antes de gravá-las.

## 5. Regras de integridade

- Alterações de seleção por YAML ou parâmetro devem ser registradas no diário da execução.
- O programa deve listar os arquivos lidos e as fontes selecionadas.
- Não afirmar que uma fonte foi pesquisada se ela apenas estiver habilitada.
- Não tentar ativar fontes sem conector direto homologado.
- Não decidir inclusão ou exclusão acadêmica com IA.
- Não descartar registros originais durante a deduplicação.
