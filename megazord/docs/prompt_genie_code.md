# Prompt para Genie Code — aplicar e executar o Megazord no Databricks

Use depois de conectar o repositório ao Databricks Workspace como Git Folder. Ajuste os dois arquivos de configuração antes de enviar o pedido:

- `megazord/config/implantacao_databricks.yaml`: pasta/código a sincronizar ou aplicar;
- `megazord/config/selecao.yaml`: arquivos de consulta e fontes bibliográficas a utilizar.

## Prompt reutilizável

Atue como engenheiro de dados e responsável técnico pela implantação do Megazord no Databricks.

Leia integralmente, antes de fazer qualquer alteração:

1. `AGENTS.md`;
2. `megazord/config/implantacao_databricks.yaml`;
3. `megazord/config/selecao.yaml`;
4. `megazord/config/fontes.yaml`;
5. os arquivos YAML selecionados em `megazord/config/consultas/`;
6. `megazord/docs/guia_databricks_para_outras_pessoas.md`;
7. `megazord/docs/guia_databricks_genie_code.md`.

### 1. Aplicar o código no Workspace

Leia os campos de implantação em `implantacao_databricks.yaml`.

- Se `modo = pasta_completa` e `aplicar_toda_a_pasta = true`, sincronize/aplique o conteúdo incluído da pasta `pasta_codigo`, respeitando as exclusões.
- Se `modo = arquivos_selecionados`, aplique exclusivamente os caminhos listados em `arquivos_selecionados`.
- Preserve a estrutura de diretórios.
- Não copie PDFs, exportações bibliográficas, dados brutos, credenciais, arquivos de ambiente ou caches.
- Não sobrescreva arquivos existentes sem comparar o conteúdo e reportar a mudança.
- A sincronização não significa executar notebooks.

### 2. Configurar consultas

Leia `execucao.consultas` em `selecao.yaml`.

- `todas_da_pasta`: liste todos os arquivos YAML da pasta indicada e inclua todos na execução; respeite `incluir_subpastas`.
- `arquivos_selecionados`: carregue somente os arquivos listados.
- `arquivo_unico`: carregue apenas o arquivo indicado.
- Valide a existência dos arquivos e a unicidade dos IDs.
- Não altere as strings de busca ou critérios acadêmicos sem apresentar a proposta e obter autorização.

### 3. Configurar fontes bibliográficas

Leia `execucao.fontes` em `selecao.yaml` e confira `fontes.yaml`.

- `selecionadas`: use somente as fontes listadas e habilitadas.
- `todas_habilitadas`: utilize todos os conectores diretos habilitados e implementados.
- Nesta versão, a busca direta por API está implementada para OpenAlex e ERIC.
- Crossref é enriquecimento pontual por DOI, não uma fonte de busca principal.
- Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES devem entrar por importação RIS/CSV até que conectores diretos sejam homologados.
- Não afirmar que uma fonte foi consultada quando apenas estiver selecionada ou habilitada.

### 4. Preparar o ambiente

- Verifique a versão do Python e a disponibilidade de Pandas, scikit-learn, Requests e PyYAML.
- Instale somente dependências necessárias e compatíveis com o compute.
- Não altere configurações globais do cluster.
- Não grave tokens, chaves ou credenciais em arquivos, notebooks ou saídas.
- Confira a pasta de destino e as permissões antes de aplicar arquivos.

### 5. Sinalizadores de segurança

- Se `executar_notebooks_apos_aplicar = false`, não execute notebooks durante a implantação.
- Se `criar_job_automaticamente = false`, não crie Jobs ou agendamentos.
- Se `executar_buscas_apos_implantar = false`, não inicie buscas após sincronizar o código.
- Se `criar_catalogo_ou_esquema = false`, não crie catálogos, esquemas, volumes ou tabelas.
- Não crie recursos persistentes sem identificar catálogo, esquema, volume e permissões aprovados.

### 6. Validação e relatório

Primeiro, execute somente a validação estrutural. Antes de qualquer busca, apresente:

1. caminho/branch de origem e destino no Workspace;
2. modo de implantação: pasta completa ou arquivos selecionados;
3. arquivos que serão aplicados;
4. pasta de consultas e todos os arquivos YAML que serão lidos;
5. fontes bibliográficas escolhidas e quais possuem conector direto;
6. limite por consulta/fonte;
7. dependências e permissões necessárias.

Aguarde autorização explícita antes de executar o piloto. Após autorização, execute somente o piloto e apresente totais por consulta/fonte, erros, limitações e os arquivos de evidência gerados.

Não invente resultados, não execute a busca definitiva sem autorização e não tome decisões finais de inclusão ou exclusão acadêmica.

---

## Pedidos rápidos

**Aplicar pasta completa sem executar buscas**

> Leia as instruções do projeto e aplique todo o conteúdo incluído da pasta megazord no caminho definido em implantacao_databricks.yaml. Respeite as exclusões. Não execute notebooks, não crie Jobs e não inicie buscas. Valide a estrutura e reporte os arquivos aplicados.

**Aplicar alguns notebooks**

> Leia implantacao_databricks.yaml e aplique somente os arquivos listados em arquivos_selecionados. Preserve os demais arquivos e não execute os notebooks.

**Executar todos os YAMLs de uma pasta**

> Leia selecao.yaml. Configure o modo todas_da_pasta para config/consultas, sem subpastas, e utilize somente OpenAlex e ERIC. Liste os arquivos e fontes efetivos. Apresente o plano e aguarde autorização antes de iniciar a busca-piloto.

**Executar arquivos e fontes específicas**

> Leia selecao.yaml. Execute somente 01_tar_e_aprendizagem.yaml e 04_letramento_em_ia.yaml, utilizando apenas ERIC, com limite piloto de 20 registros por consulta. Não altere as strings de busca.

**Adicionar uma nova fonte**

> Avalie se a fonte indicada possui API oficial adequada, autorização de acesso, sintaxe de busca, paginação e metadados suficientes. Não implemente raspagem nem anuncie integração automática antes de validar todos esses pontos. Se não houver conector homologado, mantenha a importação RIS/CSV.
