# Guia de uso do Megazord no Databricks

Este guia permite que outra pessoa pesquisadora ou equipe utilize o Megazord no próprio Databricks Workspace, selecione quais fontes bibliográficas serão consultadas e escolha se deseja sincronizar a pasta inteira ou somente arquivos específicos.

O procedimento foi desenhado para ser reutilizado em outros projetos. Cada pessoa deve configurar seu próprio repositório, branch, pasta de destino, fontes, consultas e permissões.

## 1. O que o projeto faz

O Megazord organiza a descoberta bibliográfica e o tratamento dos registros:

1. executa consultas em fontes com conector automático disponível;
2. importa exportações RIS/CSV de outras bases;
3. preserva os registros brutos;
4. normaliza metadados com Pandas;
5. identifica duplicidades exatas por DOI e possíveis duplicidades por similaridade textual com scikit-learn;
6. exporta resultados e diário de execução;
7. prepara a persistência no Databricks/Delta Lake.

O Megazord não substitui o protocolo metodológico, a leitura dos textos completos nem a decisão humana de elegibilidade.

## 2. Dois modos de aplicar o código

A configuração está em `config/implantacao_databricks.yaml`.

### Modo A — Aplicar/sincronizar a pasta completa

Use quando quiser disponibilizar todos os componentes do pacote no Databricks.

Edite:

~~~yaml
implantacao:
  modo: "pasta_completa"
  usar_pasta_git: true
  repositorio_git: "https://github.com/SEU-USUARIO/SEU-REPOSITORIO"
  branch: "main"
  pasta_codigo: "megazord"
  aplicar_toda_a_pasta: true
~~~

A sincronização por Git Folder é a opção recomendada: ela clona o repositório no workspace e mantém o vínculo com Git. O código, as configurações, os notebooks e a documentação ficam disponíveis na árvore de arquivos. A sincronização não executa os notebooks automaticamente.

**Pelo Databricks Workspace:**

1. Configure suas credenciais Git no Databricks.
2. Abra Workspace e navegue até a pasta onde deseja manter o projeto.
3. Selecione **Create > Git folder**.
4. Informe a URL do repositório e o provedor Git.
5. Escolha o nome da pasta no workspace.
6. Selecione a branch definida no YAML.
7. Conclua a clonagem e confirme que a pasta `megazord` está visível.
8. Abra os notebooks em `megazord/notebooks/databricks`.

A documentação oficial explica a criação e a gestão de Git Folders, inclusive o modo de checkout esparso para sincronizar apenas parte de um repositório.

### Modo B — Aplicar apenas arquivos selecionados

Use quando não quiser sincronizar todo o pacote ou quando for reutilizar somente os notebooks de execução.

Edite:

~~~yaml
implantacao:
  modo: "arquivos_selecionados"
  aplicar_toda_a_pasta: false
  pasta_codigo: "megazord"
  arquivos_selecionados:
    - "notebooks/databricks/01_validar_configuracao.py"
    - "notebooks/databricks/02_busca_piloto.py"
    - "notebooks/databricks/03_persistir_delta.py"
~~~

É possível importar uma pasta local inteira para um caminho do Workspace usando o Databricks CLI:

~~~bash
databricks workspace import-dir ./megazord/notebooks/databricks /Workspace/Shared/Megazord-RSL/notebooks --overwrite
~~~

Esse comando importa recursivamente o diretório de origem. As extensões dos notebooks são removidas no workspace. Use `--overwrite` somente quando desejar substituir os objetos existentes no destino.

Para importar um arquivo individual, use a operação de importação do Workspace CLI com o formato e a linguagem correspondentes. Confira os comandos da versão instalada do CLI antes de automatizar a operação.

**Importante:** `workspace import-dir` é apropriado para a pasta de notebooks/código-fonte. Para sincronizar todo o repositório, incluindo histórico, YAML e demais arquivos, prefira Git Folders.

## 3. Selecionar quais fontes serão usadas nas buscas

A seleção é configurável de duas formas: manualmente no YAML ou por parâmetro na execução.

### Opção A — Alterar manualmente

Abra `config/fontes.yaml` e ajuste `habilitada` para cada conector automático.

~~~yaml
fontes:
  openalex:
    habilitada: true
  eric:
    habilitada: false
~~~

Nesse exemplo, as buscas automáticas serão feitas somente no OpenAlex.

Para ativar OpenAlex e ERIC:

~~~yaml
fontes:
  openalex:
    habilitada: true
  eric:
    habilitada: true
~~~

As fontes Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES aparecem como fontes de importação bibliográfica. Nesta versão, não têm conector de busca direta homologado. Faça a pesquisa nas interfaces oficiais, exporte RIS/CSV e importe os arquivos no Megazord.

### Opção B — Escolher fontes por parâmetro

Na pasta `megazord`, instale as dependências e execute:

~~~bash
pip install -e ".[dev]"
~~~

Listar as fontes e seus modos de uso:

~~~bash
megazord fontes --config config/fontes.yaml
~~~

Executar somente OpenAlex:

~~~bash
megazord buscar --fontes openalex --limite 20
~~~

Executar somente ERIC:

~~~bash
megazord buscar --fontes eric --limite 20
~~~

Executar OpenAlex e ERIC:

~~~bash
megazord buscar --fontes openalex,eric --limite 20
~~~

Executar todas as fontes com conector automático que estejam habilitadas em `fontes.yaml`:

~~~bash
megazord buscar --todas-fontes-automaticas --limite 20
~~~

O parâmetro `--limite` restringe os registros recuperados por combinação de consulta e fonte. Use um limite pequeno no piloto. A ausência de `--fontes` também utiliza todas as fontes automáticas habilitadas no YAML.

Se uma fonte ainda não possui conector automático, o comando apresentará erro explicativo. Nesse caso, use `importar-ris` ou `importar-csv`.

## 4. Seleção de consultas e idiomas

As expressões ficam em `config/consultas.yaml`. Cada consulta contém identificador, eixo, idioma, expressão lógica, adaptação para o OpenAlex e adaptação para ERIC.

Para suspender uma consulta sem apagá-la:

~~~yaml
- id: "Q4_LETRAMENTO_IA_EN"
  ativa: false
~~~

Para executar uma consulta em apenas um idioma, desative temporariamente as demais consultas ou crie uma cópia versionada do arquivo de configuração. Não altere a estratégia após o início de uma busca principal sem registrar a decisão no histórico metodológico.

**Limitação importante:** os provedores possuem mecanismos e sintaxes de busca diferentes. A expressão booleana do protocolo é preservada no diário, mas a expressão enviada a cada API é uma adaptação específica do conector. Não afirme equivalência integral entre os mecanismos sem validá-la.

## 5. Parâmetros de implantação e segurança

O arquivo `config/implantacao_databricks.yaml` possui sinalizadores para controlar a aplicação:

| Campo | Função | Padrão |
|---|---|---|
| `modo` | `pasta_completa` ou `arquivos_selecionados` | pasta completa |
| `aplicar_toda_a_pasta` | Considera todos os arquivos incluídos na pasta configurada | true |
| `pasta_codigo` | Pasta raiz do pacote no repositório | megazord |
| `pasta_destino_workspace` | Destino no Workspace | Shared/Megazord-RSL |
| `arquivos_selecionados` | Arquivos a aplicar no modo seletivo | lista vazia |
| `executar_notebooks_apos_aplicar` | Executa notebooks depois da importação | false |
| `criar_job_automaticamente` | Cria fluxo agendado | false |
| `executar_buscas_apos_implantar` | Dispara buscas após a implantação | false |
| `criar_catalogo_ou_esquema` | Cria recursos do Unity Catalog | false |
| `fontes_selecionadas` | Fontes automáticas escolhidas | OpenAlex e ERIC |

Os sinalizadores são instruções de configuração para a pessoa operadora ou para o Genie Code; não são uma autorização técnica automática nem substituem permissões do workspace.

Nunca coloque credenciais no Git. Use Databricks Secrets ou o mecanismo corporativo aprovado. Não grave PDFs protegidos, tokens ou arquivos pessoais no repositório.

## 6. Usar o Genie Code para aplicar o projeto

O Genie Code pode ajudar a inspecionar arquivos, preparar notebooks, instalar dependências, adaptar caminhos e executar validações. Para reduzir o risco de alterações fora do escopo, peça que ele leia primeiro:

- `AGENTS.md` na raiz do repositório;
- `megazord/config/implantacao_databricks.yaml`;
- `megazord/config/fontes.yaml`;
- este guia.

Copie o prompt de `docs/prompt_genie_code.md` e ajuste apenas o caminho da pasta, o modo de aplicação e as fontes selecionadas.

O Genie Code reconhece arquivos de instrução `AGENTS.md` e `CLAUDE.md` no workspace. O projeto inclui `AGENTS.md` para orientar essas tarefas.

## 7. Validação antes de executar buscas

1. Execute o notebook `01_validar_configuracao.py`.
2. Confirme o protocolo, consultas ativas e fontes selecionadas.
3. Instale/valide as dependências.
4. Execute o notebook `02_busca_piloto.py` ou o comando CLI com limite de 20.
5. Inspecione os registros, os erros e o diário de execução.
6. Confirme se as strings e os campos enviados correspondem ao protocolo.
7. Só depois decida se está pronto para uma execução mais ampla.

O notebook de persistência Delta permanece bloqueado por padrão até catálogo, esquema, caminho e permissões serem configurados. A criação de Job/agendamento é uma etapa posterior.

## 8. Referências oficiais do Databricks

- Pastas Git: https://docs.databricks.com/aws/en/repos/git-operations-with-repos/
- Conceitos de pastas Git: https://docs.databricks.com/aws/pt/repos/git-folders-concepts
- Comandos Workspace CLI: https://docs.databricks.com/aws/pt/dev-tools/cli/reference/workspace-commands
- Genie Code: https://docs.databricks.com/aws/pt/genie-code/
- Instruções personalizadas do Genie Code: https://docs.databricks.com/aws/en/genie-code/instructions
