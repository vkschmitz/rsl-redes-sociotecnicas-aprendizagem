# Guia de uso do RSL Research Toolkit no Databricks

Este guia permite que outras pessoas pesquisadoras ou equipes reutilizem o RSL Research Toolkit em seus próprios Databricks Workspaces. A configuração separa três decisões independentes:

1. **Quais arquivos do projeto serão sincronizados ou aplicados no Workspace.**
2. **Quais grupos de consultas bibliográficas serão executados.**
3. **Quais fontes/repositórios acadêmicos serão utilizados na busca.**

A configuração pode ser alterada manualmente nos arquivos YAML ou solicitada ao Genie Code. A automação não substitui o protocolo metodológico, a leitura dos textos completos nem a decisão humana de elegibilidade.

## 1. O que o projeto faz

O RSL Research Toolkit organiza a descoberta bibliográfica e o tratamento dos registros:

- executa consultas em fontes com conector automático disponível;
- importa exportações RIS/CSV de outras bases;
- preserva os registros brutos;
- normaliza metadados com Pandas;
- identifica duplicidades exatas por DOI e possíveis duplicidades por similaridade textual com scikit-learn;
- exporta resultados e diário de execução;
- prepara a persistência no Databricks/Delta Lake.

Nesta versão, OpenAlex e ERIC possuem conectores de busca direta. Crossref é utilizado para enriquecimento pontual por DOI. Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES são recebidos por exportação bibliográfica RIS/CSV até que conectores diretos sejam homologados.

## 2. Adicionar o repositório ao Databricks

A opção recomendada é utilizar Git Folders:

1. Configure suas credenciais Git no Databricks.
2. Abra **Workspace** e navegue até a pasta onde deseja manter o projeto.
3. Selecione **Create > Git folder**.
4. Informe a URL do repositório e o provedor Git.
5. Escolha o nome da pasta no Workspace.
6. Selecione a branch desejada.
7. Conclua a clonagem e confirme que a pasta `rsl_research_toolkit` está visível.
8. Abra os notebooks em `rsl_research_toolkit/notebooks/databricks`.

Repositório de referência:

`https://github.com/vkschmitz/rsl-redes-sociotecnicas-aprendizagem`

A sincronização por Git Folder disponibiliza o código, as configurações, os notebooks e a documentação no Workspace. **Sincronizar arquivos não significa executar notebooks nem realizar buscas.**

## 3. Escolher quais arquivos do projeto serão aplicados

A configuração está em `config/implantacao_databricks.yaml`.

### Modo A — Aplicar/sincronizar a pasta do projeto

Use quando quiser disponibilizar o pacote completo no Databricks:

~~~yaml
implantacao:
  modo: "pasta_completa"
  usar_pasta_git: true
  repositorio_git: "https://github.com/SEU-USUARIO/SEU-REPOSITORIO"
  branch: "main"
  pasta_codigo: "rsl_research_toolkit"
  aplicar_toda_a_pasta: true
  incluir:
    - "config/**"
    - "src/**"
    - "notebooks/databricks/**"
    - "docs/**"
    - "README.md"
    - "pyproject.toml"
    - "requirements.txt"
  excluir:
    - ".venv/**"
    - "venv/**"
    - "__pycache__/**"
    - ".pytest_cache/**"
    - "dados/**"
    - ".env"
    - "*.token"
    - "*.pem"
    - "*.pdf"
    - "*.ris"
    - "*.bib"
~~~

Nesse modo, a pessoa operadora ou o Genie Code considera os arquivos incluídos sob `pasta_codigo`, respeitando as exclusões. A sincronização completa do repositório por Git Folder é preferível quando a equipe precisa manter o vínculo com o Git.

### Modo B — Aplicar apenas arquivos selecionados

Use quando quiser disponibilizar somente alguns notebooks ou componentes:

~~~yaml
implantacao:
  modo: "arquivos_selecionados"
  aplicar_toda_a_pasta: false
  pasta_codigo: "rsl_research_toolkit"
  arquivos_selecionados:
    - "notebooks/databricks/01_validar_configuracao.py"
    - "notebooks/databricks/02_busca_piloto.py"
    - "notebooks/databricks/03_persistir_delta.py"
~~~

Se utilizar o Databricks CLI para importar uma pasta de notebooks, confira a versão instalada e o destino antes de aplicar. Exemplo de importação de diretório:

~~~bash
databricks workspace import-dir ./rsl_research_toolkit/notebooks/databricks /Workspace/Shared/RSL Research Toolkit-RSL/notebooks
~~~

Use a opção de sobrescrita somente quando desejar substituir objetos que já existem no destino. Para sincronizar o repositório completo, incluindo histórico, YAML e documentação, prefira Git Folders.

**Distinção importante:** `implantacao.modo` controla quais arquivos de código/documentação serão disponibilizados no Workspace. Ele não escolhe quais consultas bibliográficas serão executadas.

## 4. Escolher quais consultas serão executadas

A seleção dos grupos de consultas fica em `config/selecao.yaml`. Os grupos temáticos estão separados em arquivos na pasta `config/consultas`.

### Opção A — Executar todos os arquivos YAML de uma pasta

~~~yaml
execucao:
  consultas:
    modo: "todas_da_pasta"
    pasta: "config/consultas"
    incluir_subpastas: false
    arquivos_selecionados: []
    arquivo_unico: "config/consultas.yaml"
~~~

Com esse modo, o RSL Research Toolkit lê todos os arquivos `.yaml` e `.yml` da pasta indicada, em ordem alfabética. Para incluir também subpastas, altere `incluir_subpastas` para `true`.

Estrutura atual de exemplo:

- `config/consultas/01_tar_e_aprendizagem.yaml`
- `config/consultas/02_redes_sociotecnicas.yaml`
- `config/consultas/03_letramento_de_dados.yaml`
- `config/consultas/04_letramento_em_ia.yaml`
- `config/consultas/05_mediacao_tecnologica.yaml`

Para acrescentar um novo eixo, crie outro arquivo YAML com uma lista `consultas:`, identificadores únicos e os campos de adaptação dos conectores disponíveis.

### Opção B — Executar apenas arquivos escolhidos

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

O RSL Research Toolkit interrompe a validação se um dos arquivos informados não existir ou se houver identificadores de consulta duplicados.

### Opção C — Executar um único arquivo

~~~yaml
execucao:
  consultas:
    modo: "arquivo_unico"
    arquivo_unico: "config/consultas.yaml"
~~~

A configuração antiga `config/consultas.yaml` continua disponível para compatibilidade com execuções que utilizem um único arquivo.

## 5. Escolher quais fontes/repositórios acadêmicos serão pesquisados

A seleção das fontes desta execução fica em `config/selecao.yaml`, na seção `execucao.fontes`. A disponibilidade técnica de cada conector é controlada em `config/fontes.yaml`. O arquivo `config/implantacao_databricks.yaml` é reservado à aplicação/sincronização do código no Workspace.

### Opção A — Escolher as fontes manualmente

Edite a seção `execucao.fontes` de `config/selecao.yaml`:

~~~yaml
execucao:
  fontes:
    usar_todas_as_fontes_automaticas_habilitadas: false
    fontes_selecionadas:
      - "openalex"
      - "eric"
  limite_por_consulta_fonte: 20
~~~

As bases que entram por exportação manual (RIS/CSV) podem ser registradas no diário de importação e no campo de proveniência de cada arquivo; não as inclua como conectores de busca direta enquanto não estiverem homologadas.

Para pesquisar somente no OpenAlex:

~~~yaml
execucao:
  fontes:
    usar_todas_as_fontes_automaticas_habilitadas: false
    fontes_selecionadas:
      - "openalex"
~~~

Para pesquisar somente no ERIC:

~~~yaml
execucao:
  fontes:
    usar_todas_as_fontes_automaticas_habilitadas: false
    fontes_selecionadas:
      - "eric"
~~~

Para utilizar OpenAlex e ERIC:

~~~yaml
execucao:
  fontes:
    usar_todas_as_fontes_automaticas_habilitadas: false
    fontes_selecionadas:
      - "openalex"
      - "eric"
~~~

### Opção B — Utilizar todas as fontes automáticas habilitadas

~~~yaml
buscas:
  usar_todas_as_fontes_automaticas_habilitadas: true
  fontes_selecionadas: []
~~~

O RSL Research Toolkit utilizará somente os conectores de busca direta implementados e habilitados em `config/fontes.yaml`. Nesta versão, isso significa OpenAlex e ERIC.

### O papel de cada configuração

| Arquivo/campo | Responsabilidade |
|---|---|
| `config/fontes.yaml` — `habilitada` | Indica se o conector está disponível para uso |
| `config/fontes.yaml` — `habilitada` | Indica se o conector está disponível para uso |
| `config/selecao.yaml` — `execucao.fontes.fontes_selecionadas` | Define quais fontes entram nesta execução |
| `config/selecao.yaml` — `usar_todas_as_fontes_automaticas_habilitadas` | Ativa todos os conectores diretos habilitados |
| `config/selecao.yaml` — `execucao.consultas` | Define quais arquivos de consulta serão lidos |
| `config/implantacao_databricks.yaml` | Define quais arquivos do pacote serão aplicados/sincronizados no Workspace |

Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES ainda não possuem conectores de busca direta homologados neste projeto. Faça a pesquisa nas interfaces oficiais, exporte RIS/CSV e importe os arquivos no RSL Research Toolkit. Selecionar uma fonte no YAML não cria um conector automaticamente.

## 6. Executar pela linha de comando

Na pasta `rsl_research_toolkit`, instale as dependências:

~~~bash
pip install -e ".[dev]"
~~~

Validar consultas, fontes e configuração de implantação:

~~~bash
rsl-research-toolkit validar --selecao config/selecao.yaml
~~~

Executar todas as consultas da pasta, utilizando OpenAlex e ERIC:

~~~bash
rsl-research-toolkit buscar --selecao config/selecao.yaml --pasta-consultas config/consultas --todos-consultas-da-pasta --fontes openalex,eric --limite 20
~~~

Executar apenas dois arquivos e somente no ERIC:

~~~bash
rsl-research-toolkit buscar --selecao config/selecao.yaml --pasta-consultas config/consultas --arquivos-consulta 01_tar_e_aprendizagem.yaml,04_letramento_em_ia.yaml --fontes eric --limite 20
~~~

Executar todas as fontes automáticas habilitadas:

~~~bash
rsl-research-toolkit buscar --selecao config/selecao.yaml --todas-fontes-automaticas --limite 20
~~~

Os parâmetros da linha de comando sobrescrevem a seleção do YAML apenas para aquela execução. A configuração efetiva, os arquivos lidos e as fontes acionadas devem permanecer registrados no diário.

## 7. Usar o Genie Code para configurar o projeto

O Genie Code pode inspecionar os arquivos, preparar notebooks, validar dependências e executar o fluxo autorizado. Antes de qualquer alteração, peça que ele leia:

- `AGENTS.md`;
- `config/implantacao_databricks.yaml`;
- `config/fontes.yaml`;
- `config/selecao.yaml`;
- a pasta `config/consultas`;
- este guia;
- `docs/prompt_genie_code.md`.

Exemplos de pedidos:

**Aplicar a pasta completa do pacote**

> Leia AGENTS.md e implantacao_databricks.yaml. Aplique/sincronize toda a pasta rsl_research_toolkit, respeitando os padrões incluir e excluir. Não execute notebooks, Jobs nem buscas. Valide a estrutura e informe o que foi disponibilizado.

**Aplicar apenas arquivos selecionados**

> Leia implantacao_databricks.yaml e aplique somente os arquivos listados em arquivos_selecionados. Não altere outros notebooks ou pastas.

**Executar todos os grupos de consulta de uma pasta**

> Configure selecao.yaml para executar todos os arquivos YAML da pasta config/consultas, sem incluir subpastas. Utilize as fontes selecionadas em selecao.yaml, na seção execucao.fontes. Antes de executar a busca-piloto, liste os arquivos, consultas e fontes e aguarde minha autorização.

**Escolher apenas alguns grupos de consulta e uma fonte**

> Configure selecao.yaml para executar somente 01_tar_e_aprendizagem.yaml e 04_letramento_em_ia.yaml. Em selecao.yaml, selecione somente ERIC em execucao.fontes.fontes_selecionadas. Valide os arquivos e mostre o plano, sem iniciar buscas.

**Criar um novo grupo de consulta**

> Crie um novo arquivo YAML na pasta config/consultas para o eixo que vou informar. Use identificadores únicos, consultas em português e inglês e campos compatíveis com os conectores existentes. Não altere as consultas anteriores nem amplie o escopo metodológico sem me apresentar a proposta.

O prompt reutilizável está em `docs/prompt_genie_code.md`.

## 8. Parâmetros de segurança e implantação

O arquivo `config/implantacao_databricks.yaml` possui sinalizadores para controlar a aplicação:

| Campo | Função | Padrão |
|---|---|---|
| `implantacao.modo` | `pasta_completa` ou `arquivos_selecionados` | pasta completa |
| `implantacao.aplicar_toda_a_pasta` | Considera os arquivos incluídos na pasta configurada | true |
| `implantacao.incluir` / `excluir` | Define arquivos incluídos e excluídos na aplicação | listas configuradas |
| `implantacao.arquivos_selecionados` | Arquivos a aplicar no modo seletivo | lista vazia |
| `implantacao.executar_notebooks_apos_aplicar` | Executa notebooks depois da aplicação | false |
| `implantacao.criar_job_automaticamente` | Cria fluxo agendado | false |
| `implantacao.executar_buscas_apos_implantar` | Dispara buscas após a implantação | false |
| `implantacao.criar_catalogo_ou_esquema` | Cria recursos do Unity Catalog | false |

| `buscas.limite_por_consulta_e_fonte` | Limite da execução-piloto | 20 |

A seleção das fontes bibliográficas e das consultas fica em `config/selecao.yaml`, na seção `execucao`. Os sinalizadores de implantação são instruções para a pessoa operadora ou para o Genie Code; não são uma autorização técnica automática nem substituem permissões do Workspace.

Nunca coloque credenciais no Git. Use Databricks Secrets ou o mecanismo corporativo aprovado. Não grave PDFs protegidos, tokens ou arquivos pessoais no repositório.

## 9. Validação antes de executar buscas

1. Conecte o Git Folder à branch correta.
2. Execute o notebook `01_validar_configuracao.py`.
3. Confira os arquivos de consulta selecionados.
4. Confirme as fontes habilitadas e selecionadas.
5. Instale/valide as dependências.
6. Execute o notebook `02_busca_piloto.py` ou o comando CLI com limite reduzido.
7. Inspecione os registros, os erros e o diário de execução.
8. Confirme se as strings e os campos enviados correspondem ao protocolo.
9. Só depois decida se está pronto para uma execução mais ampla.

O notebook de persistência Delta permanece bloqueado por padrão até catálogo, esquema, caminho e permissões serem configurados. A criação de Job/agendamento é uma etapa posterior.

## 10. Referências oficiais do Databricks

- Pastas Git: https://docs.databricks.com/aws/en/repos/git-operations-with-repos/
- Conceitos de pastas Git: https://docs.databricks.com/aws/pt/repos/git-folders-concepts
- Comandos Workspace CLI: https://docs.databricks.com/aws/pt/dev-tools/cli/reference/workspace-commands
- Genie Code: https://docs.databricks.com/aws/pt/genie-code/
- Instruções personalizadas do Genie Code: https://docs.databricks.com/aws/en/genie-code/instructions
