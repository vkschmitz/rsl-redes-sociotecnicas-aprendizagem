# Guia de implantação do Megazord no Databricks

Este guia foi preparado para que outras pessoas pesquisadoras e equipes possam instalar o Megazord em seus próprios workspaces, aplicar o pacote inteiro ou somente uma pasta/arquivos escolhidos e executar buscas bibliográficas por meio das fontes habilitadas.

O projeto mantém a documentação em português. Os descritores acadêmicos podem permanecer em inglês quando forem os termos utilizados pela literatura.

## 1. Dois controles diferentes

O projeto separa a implantação do código da configuração da pesquisa:

| Arquivo | O que controla |
|---|---|
| `config/implantacao_databricks.yaml` | Quais pastas/arquivos do pacote serão sincronizados ou aplicados no Databricks Workspace |
| `config/selecao.yaml` | Quais arquivos de consulta serão lidos, se serão todos os YAML de uma pasta ou apenas alguns, e quais fontes bibliográficas serão utilizadas |
| `config/fontes.yaml` | Quais conectores existem e estão habilitados |
| `config/consultas/` | Consultas agrupadas por eixo temático |

**Não misture os dois níveis:** aplicar todo o código de uma pasta não significa executar todas as consultas da revisão.

## 2. Aplicar/sincronizar o projeto no Databricks

### Opção recomendada — Git Folder

Use Git Folders quando quiser manter todo o projeto conectado ao GitHub, incluindo código, notebooks, configurações e documentação.

1. Configure suas credenciais Git no Databricks Workspace.
2. Abra **Workspace** e navegue até a pasta onde deseja manter o projeto.
3. Selecione **Create > Git folder**.
4. Informe a URL do repositório:
   `https://github.com/vkschmitz/rsl-redes-sociotecnicas-aprendizagem`.
5. Escolha o nome da pasta no Workspace.
6. Selecione a branch que contém a implementação aprovada.
7. Conclua a clonagem e confirme que o repositório está disponível.
8. Abra `megazord/notebooks/databricks`.

Para sincronizar somente uma parte de um repositório grande, avalie o modo de checkout esparso de Git Folders. Para este projeto, a pasta de código principal é `megazord`.

### Opção alternativa — importar diretório pelo Databricks CLI

Quando o código já estiver disponível em uma máquina local com o Databricks CLI configurado, é possível importar recursivamente a pasta de notebooks:

~~~bash
databricks workspace import-dir ./megazord/notebooks/databricks /Workspace/Shared/Megazord-RSL/notebooks --overwrite
~~~

O comando importa o diretório de origem recursivamente. As extensões dos notebooks são removidas no Workspace. Utilize `--overwrite` somente quando desejar substituir objetos existentes no destino.

Para sincronizar o pacote completo — incluindo arquivos YAML, código-fonte, documentação e histórico Git — prefira Git Folders. O comando `workspace import-dir` é mais adequado a diretórios de arquivos/notebooks preparados para importação.

## 3. Escolher se será aplicada a pasta completa ou arquivos selecionados

Edite `config/implantacao_databricks.yaml`.

### Aplicar o pacote completo

~~~yaml
implantacao:
  modo: "pasta_completa"
  usar_pasta_git: true
  pasta_codigo: "megazord"
  aplicar_toda_a_pasta: true
~~~

Nesse modo, o Genie Code deve considerar todo o conteúdo da pasta `megazord`, respeitando `incluir` e `excluir`. A sincronização por Git Folder é a forma mais simples de disponibilizar a árvore completa.

### Aplicar apenas arquivos escolhidos

~~~yaml
implantacao:
  modo: "arquivos_selecionados"
  aplicar_toda_a_pasta: false
  pasta_codigo: "megazord"
  arquivos_selecionados:
    - "notebooks/databricks/01_validar_configuracao.py"
    - "notebooks/databricks/02_busca_piloto.py"
~~~

Os caminhos são relativos à pasta `megazord`. O Genie Code deve aplicar somente os itens listados. Não deve alterar outras pastas.

**Importante:** esses campos são instruções declarativas para o Genie Code e para o procedimento de implantação. Eles não fazem upload sozinhos. A pessoa operadora continua responsável por conferir o destino e as permissões.

## 4. Selecionar quais consultas executar

A seleção das consultas ocorre em `config/selecao.yaml`.

### Executar todos os arquivos de uma pasta

~~~yaml
execucao:
  consultas:
    modo: "todas_da_pasta"
    pasta: "config/consultas"
    incluir_subpastas: false
    arquivos_selecionados: []
~~~

O Megazord carrega todos os arquivos `.yaml` e `.yml` da pasta indicada, em ordem alfabética. Se `incluir_subpastas: true`, também percorre os diretórios internos.

### Executar somente alguns arquivos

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

### Utilizar um único arquivo

~~~yaml
execucao:
  consultas:
    modo: "arquivo_unico"
    arquivo_unico: "config/consultas.yaml"
~~~

Cada arquivo deve ter uma lista `consultas:` e identificadores únicos. O sistema interrompe a validação quando encontra arquivos ausentes ou identificadores repetidos.

## 5. Selecionar as bases/fontes bibliográficas

A lista de fontes também fica em `config/selecao.yaml`:

~~~yaml
execucao:
  fontes:
    modo: "selecionadas"
    selecionadas:
      - "openalex"
      - "eric"
~~~

Nesta versão, as fontes com busca direta por API são:

| Identificador | Fonte | Aplicação |
|---|---|---|
| `openalex` | OpenAlex | Busca textual de trabalhos acadêmicos |
| `eric` | ERIC | Busca especializada em Educação |

Para utilizar todas as fontes com API habilitadas em `fontes.yaml`:

~~~yaml
execucao:
  fontes:
    modo: "todas_habilitadas"
    selecionadas: []
~~~

Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo de Teses e Dissertações CAPES ainda não têm conector de busca direta homologado no projeto. Pesquise nas interfaces oficiais e importe as exportações RIS/CSV. Crossref é usado para enriquecimento pontual por DOI e não será contabilizado como uma base de busca principal.

## 6. Executar e validar pela linha de comando

Na pasta `megazord`, instale as dependências:

~~~bash
pip install -e ".[dev]"
~~~

Validar a configuração:

~~~bash
megazord validar --selecao config/selecao.yaml --fontes-config config/fontes.yaml
~~~

Executar todos os arquivos da pasta de consultas em OpenAlex e ERIC:

~~~bash
megazord buscar --selecao config/selecao.yaml --pasta-consultas config/consultas --todos-consultas-da-pasta --fontes openalex,eric --limite 20
~~~

Executar apenas arquivos escolhidos em ERIC:

~~~bash
megazord buscar --selecao config/selecao.yaml --pasta-consultas config/consultas --arquivos-consulta 01_tar_e_aprendizagem.yaml,04_letramento_em_ia.yaml --fontes eric --limite 20
~~~

Utilizar todas as fontes automáticas habilitadas:

~~~bash
megazord buscar --todas-fontes-habilitadas --limite 20
~~~

Se `--limite` não for informado, o Megazord utiliza `limite_por_consulta_fonte` em `selecao.yaml`. Na primeira execução, mantenha um limite baixo.

## 7. Utilizar o Genie Code

O Genie Code reconhece instruções em `AGENTS.md` no workspace. Este repositório inclui esse arquivo para orientar o assistente sobre idioma, integridade acadêmica, seleção de pastas e limites de execução.

Antes de pedir a implantação, leia:

- `AGENTS.md`;
- `config/implantacao_databricks.yaml`;
- `config/selecao.yaml`;
- `config/fontes.yaml`;
- `docs/guia_databricks_genie_code.md`;
- `docs/prompt_genie_code.md`.

Prompts prontos:

**Aplicar pasta completa, sem executar buscas:**

> Leia as instruções do projeto e aplique o conteúdo completo de `megazord` no caminho definido em `implantacao_databricks.yaml`. Respeite as exclusões. Não execute notebooks, não crie Jobs e não inicie buscas. Valide a estrutura e reporte os arquivos aplicados.

**Aplicar somente alguns notebooks:**

> Leia `implantacao_databricks.yaml` e aplique exclusivamente os caminhos listados em `arquivos_selecionados`. Preserve os demais arquivos e não execute os notebooks.

**Selecionar consultas e bases:**

> Leia `selecao.yaml`. Configure o modo para executar todos os arquivos YAML de `config/consultas`, sem subpastas, e utilizar somente OpenAlex e ERIC. Liste os arquivos e as fontes que serão utilizados. Não execute a busca antes de me mostrar a configuração final.

**Executar um piloto:**

> Depois de validar a configuração, execute uma busca-piloto com limite de 20 registros por combinação consulta/fonte, usando somente as fontes e os arquivos selecionados no YAML. Preserve respostas brutas, metadados normalizados, candidatos a duplicidade, diário e erros. Não realize triagem automática.

O prompt completo está em `docs/prompt_genie_code.md`.

## 8. Segurança e integridade

- Nunca armazene chaves de API ou tokens no Git.
- Utilize Databricks Secrets ou o mecanismo corporativo aprovado.
- Não contorne login, CAPTCHA, paywall, limites ou termos de uso.
- Não baixe nem publique PDFs protegidos.
- A busca-piloto não equivale à execução definitiva da revisão.
- Preserve arquivos brutos e proveniência.
- Similaridade de títulos gera candidatos à duplicidade, não exclusão automática.
- A elegibilidade final permanece uma decisão acadêmica humana.
- Não crie catálogo, esquema, volume, tabela ou Job sem conferir permissões e obter autorização.

## 9. Referências oficiais do Databricks

- Pastas Git: https://docs.databricks.com/aws/en/repos/git-operations-with-repos/
- Conceitos de pastas Git: https://docs.databricks.com/aws/pt/repos/git-folders-concepts
- Comandos Workspace CLI: https://docs.databricks.com/aws/pt/dev-tools/cli/reference/workspace-commands
- Genie Code: https://docs.databricks.com/aws/pt/genie-code/
- Instruções personalizadas do Genie Code: https://docs.databricks.com/aws/en/genie-code/instructions
