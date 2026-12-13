# Prompt para Genie Code — aplicar o Megazord no Databricks

Use este prompt depois de adicionar o repositório ao Databricks Workspace como Git Folder ou depois de disponibilizar a pasta de código no Workspace.

Antes de enviar, ajuste o caminho de origem, o modo de aplicação e a seleção de fontes no arquivo `megazord/config/implantacao_databricks.yaml`.

---

## Prompt reutilizável

Atue como engenheiro de dados e engenheiro de software responsável por implantar este projeto no Databricks.

Leia integralmente, antes de fazer qualquer alteração:

1. `AGENTS.md`;
2. `megazord/config/implantacao_databricks.yaml`;
3. `megazord/config/fontes.yaml`;
4. `megazord/config/consultas.yaml`;
5. `megazord/docs/guia_databricks_para_outras_pessoas.md).

### 1. Respeitar a seleção de pasta

Leia os valores de `implantacao.modo`, `implantacao.aplicar_toda_a_pasta`, `implantacao.pasta_codigo`, `implantacao.incluir`, `implantacao.excluir` e `implantacao.arquivos_selecionados`.

- Se `modo = pasta_completa` e `aplicar_toda_a_pasta = true`, inspecione todos os arquivos da pasta `pasta_codigo`, respeitando integralmente as exclusões e incluindo documentação, configurações, código e notebooks indicados.
- Se `modo = arquivos_selecionados`, aplique exclusivamente os arquivos de `arquivos_selecionados`.
- Não copie arquivos de dados, PDFs, exportações bibliográficas, segredos, ambientes virtuais ou caches.
- Não substitua arquivos existentes sem comparar o conteúdo e explicar o impacto.
- Preserve os nomes e a organização das pastas.

### 2. Preparar o ambiente

- Identifique o caminho efetivo da pasta no Workspace.
- Verifique versão de Python e disponibilidade de Pandas, scikit-learn, Requests e PyYAML.
- Instale somente dependências necessárias e compatíveis com o compute atual.
- Não altere configurações globais do cluster.
- Não grave tokens, chaves ou credenciais em arquivos, notebooks ou saídas.

### 3. Selecionar as fontes bibliográficas

Leia `buscas.fontes_selecionadas` e `buscas.usar_todas_as_fontes_automaticas_habilitadas` em `implantacao_databricks.yaml`, além do campo `habilitada` em `fontes.yaml`.

- Se `usar_todas_as_fontes_automaticas_habilitadas = true`, utilize todos os conectores automáticos habilitados e implementados.
- Caso contrário, utilize somente as fontes explicitamente listadas em `fontes_selecionadas`, desde que habilitadas.
- Nesta versão, os conectores de busca automática são OpenAlex e ERIC.
- Crossref é somente enriquecimento pontual por DOI.
- Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES devem ser tratados como fontes de importação RIS/CSV até que um conector direto seja homologado.
- Nunca declare que uma fonte foi consultada se ela apenas estiver configurada.

### 4. Aplicar e validar os códigos

- Inspecione os notebooks na pasta configurada.
- Crie ou atualize os notebooks no caminho de destino especificado, preservando os códigos-fonte originais.
- Primeiro execute somente o notebook de validação de configuração.
- Verifique imports, caminhos relativos e leitura dos arquivos YAML.
- Faça testes unitários sem chamadas externas sempre que possível.
- Informe quais arquivos foram aplicados e quais ficaram pendentes.

### 5. Respeitar os sinalizadores de execução

- Se `executar_notebooks_apos_aplicar = false`, não execute notebooks além das validações explicitamente solicitadas.
- Se `executar_buscas_apos_implantar = false`, não execute buscas bibliográficas.
- Se `criar_job_automaticamente = false`, não crie Jobs ou agendamentos.
- Se `criar_catalogo_ou_esquema = false`, não crie catálogos, esquemas, volumes ou tabelas.
- Não crie recursos persistentes sem identificar catálogo, esquema, volume e permissões aprovados.

### 6. Relatório final

Ao terminar, informe:

1. caminho de origem e caminho de destino;
2. modo utilizado: pasta completa ou arquivos selecionados;
3. arquivos aplicados, ignorados e pendentes;
4. bibliotecas instaladas e versões;
5. fontes selecionadas e quais têm conector automático;
6. validações executadas e respectivos resultados;
7. limitações e erros;
8. ações que não foram executadas por estarem desabilitadas no YAML.

Não invente resultados, não execute buscas definitivas e não tome decisões de inclusão ou exclusão acadêmica.

---

## Exemplos de pedidos curtos após configurar o YAML

**Aplicar pasta completa:**

> Leia as instruções do projeto e aplique todos os códigos da pasta indicada em implantacao_databricks.yaml. Preserve a estrutura e não execute buscas ainda. Valide imports e configuração e reporte o que foi aplicado.

**Aplicar somente notebooks selecionados:**

> Leia a configuração e aplique somente os arquivos listados em arquivos_selecionados. Não altere outros notebooks ou pastas.

**Executar busca-piloto em fontes escolhidas:**

> Confira as fontes habilitadas e selecionadas no YAML. Execute apenas uma busca-piloto, com o limite configurado, nas fontes automáticas selecionadas. Preserve respostas brutas, diário e erros. Não faça triagem automática.

**Alterar fontes:**

> Leia fontes.yaml e implantacao_databricks.yaml. Altere a seleção para executar somente OpenAlex, mantendo ERIC desativada para esta execução. Não altere as estratégias de busca nem inicie a coleta antes de reportar a configuração final.
