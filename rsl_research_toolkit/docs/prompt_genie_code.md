# Prompt para Genie Code — aplicar e executar o RSL Research Toolkit no Databricks

Use este prompt depois de adicionar o repositório ao Databricks Workspace como Git Folder ou depois de disponibilizar a pasta de código no Workspace.

Antes de enviar, confira:
- `rsl_research_toolkit/config/implantacao_databricks.yaml`: quais arquivos do pacote serão aplicados/sincronizados no Workspace;
- `rsl_research_toolkit/config/selecao.yaml`: quais arquivos de consultas e quais fontes/repositórios acadêmicos serão usados;
- `rsl_research_toolkit/config/fontes.yaml`: quais conectores estão tecnicamente habilitados.

---

## Prompt reutilizável

Atue como engenheiro de dados e engenheiro de software responsável por configurar e executar o RSL Research Toolkit de revisão bibliográfica no Databricks.

**Repositório:**

`https://github.com/vkschmitz/rsl-redes-sociotecnicas-aprendizagem`

**Objetivo:** disponibilizar o código no Workspace, validar o ambiente e preparar/realizar uma busca-piloto reproduzível nas fontes bibliográficas selecionadas.

### 1. Ler as instruções e configurações antes de agir

Leia integralmente:

1. `AGENTS.md`;
2. `rsl_research_toolkit/config/implantacao_databricks.yaml`;
3. `rsl_research_toolkit/config/fontes.yaml`;
4. `rsl_research_toolkit/config/selecao.yaml`;
5. os arquivos YAML presentes na pasta de consultas definida em `selecao.yaml`;
6. `rsl_research_toolkit/docs/guia_databricks_para_outras_pessoas.md`;
7. este prompt e o README do RSL Research Toolkit.

Mantenha toda a documentação, os comentários novos, as mensagens e os nomes dos artefatos em português sempre que possível.

Preserve a descrição About do repositório exatamente como está:

"Revisão Sistemática de Literatura, utilizando bibliotecas Pandas e o scikit-learn, ambas de código aberto."

Não substitua, traduza nem reescreva essa descrição.

### 2. Definir quais arquivos do projeto serão aplicados no Workspace

Leia os campos:

- `implantacao.modo`;
- `implantacao.aplicar_toda_a_pasta`;
- `implantacao.pasta_codigo`;
- `implantacao.incluir`;
- `implantacao.excluir`;
- `implantacao.arquivos_selecionados`;
- `implantacao.usar_pasta_git`;
- `implantacao.repositorio_git`;
- `implantacao.branch`;
- `implantacao.pasta_destino_workspace`.

Regras:

- Se `modo = pasta_completa` e `aplicar_toda_a_pasta = true`, disponibilize todos os arquivos elegíveis da pasta `pasta_codigo`, respeitando as listas de inclusão e exclusão.
- Se `modo = arquivos_selecionados`, aplique exclusivamente os caminhos listados em `arquivos_selecionados`.
- Preserve a estrutura das pastas.
- Não copie PDFs, exportações bibliográficas, arquivos de dados, segredos, ambientes virtuais ou caches.
- Não substitua arquivos existentes sem comparar o conteúdo e explicar o impacto.
- Diferencie sincronização Git Folder, importação de arquivos e execução de notebooks. Uma operação não implica automaticamente as outras.

### 3. Selecionar os grupos de consultas

Leia `execucao.consultas` em `rsl_research_toolkit/config/selecao.yaml`.

- Se `modo = todas_da_pasta`, liste e utilize todos os arquivos YAML da pasta configurada.
- Se `incluir_subpastas = true`, considere também as subpastas.
- Se `modo = arquivos_selecionados`, utilize exclusivamente os arquivos listados em `arquivos_selecionados`.
- Se `modo = arquivo_unico`, utilize somente `arquivo_unico`.
- Verifique se os arquivos existem, se possuem o campo `consultas` e se os identificadores são únicos.
- Não altere as expressões de busca sem apresentar a proposta e obter autorização.

### 4. Selecionar as fontes/repositórios acadêmicos

Leia `execucao.fontes` em `rsl_research_toolkit/config/selecao.yaml` e o estado dos conectores em `rsl_research_toolkit/config/fontes.yaml`.

- Se `usar_todas_as_fontes_automaticas_habilitadas = true`, utilize todos os conectores automáticos habilitados e implementados.
- Caso contrário, utilize somente os nomes informados em `execucao.fontes.fontes_selecionadas`, desde que estejam habilitados.
- Nesta versão, os conectores de busca direta são OpenAlex e ERIC.
- Crossref é utilizado para enriquecimento pontual por DOI, não como uma base de busca principal.
- Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES devem ser tratados como fontes de importação RIS/CSV, até que conectores diretos sejam homologados.
- Não declarar que uma base foi pesquisada se ela apenas estiver habilitada, configurada ou disponível para importação.

Se eu informar fontes por mensagem, confira se possuem conector direto homologado. Não tente contornar autenticação, CAPTCHA, paywall, limites de API ou termos de uso.

### 5. Validar o ambiente Databricks

- Identifique a localização efetiva do Git Folder no Workspace.
- Verifique a versão do Python e a disponibilidade de Pandas, scikit-learn, Requests e PyYAML.
- Instale somente dependências necessárias e compatíveis com o compute atual.
- Não altere configurações globais do cluster.
- Não grave tokens, chaves ou credenciais em arquivos, notebooks, logs ou saídas.
- Verifique conectividade HTTPS somente para as APIs que serão utilizadas.
- Informe limitações de rede, credenciais, permissões ou dependências.

### 6. Fazer a validação antes de coletar dados

Execute primeiro apenas a validação da configuração:

```bash
rsl-research-toolkit validar --selecao config/selecao.yaml
```

Apresente antes da busca:

1. modo de aplicação do código: pasta completa ou arquivos selecionados;
2. caminho de origem e destino;
3. arquivos que serão sincronizados/aplicados;
4. modo de seleção das consultas;
5. pasta de consultas;
6. arquivos YAML de consultas encontrados;
7. fontes acadêmicas selecionadas;
8. quais fontes têm API direta e quais exigem importação RIS/CSV;
9. limite por consulta e fonte;
10. etapas que serão executadas.

Não inicie a busca neste momento. Aguarde minha autorização.

### 7. Executar busca-piloto somente após autorização

Depois que eu autorizar:

- execute apenas uma busca-piloto;
- respeite o limite configurado em `buscas.limite_por_consulta_e_fonte`, salvo orientação explícita diferente;
- use apenas os arquivos de consulta e fontes aprovados;
- preserve respostas brutas, metadados normalizados, diário, erros e proveniência;
- registre a expressão lógica protocolada e a adaptação efetivamente enviada a cada API;
- registre data/hora, parâmetros, totais informados pela fonte e totais recuperados;
- não descarte registros originais;
- trate similaridade como indicação de possível duplicidade, para conferência humana;
- não tome decisões finais de inclusão ou exclusão.

### 8. Respeitar todos os sinalizadores operacionais

- Se `executar_notebooks_apos_aplicar = false`, não execute notebooks após a aplicação, exceto validação explicitamente autorizada.
- Se `executar_buscas_apos_implantar = false`, não execute buscas bibliográficas.
- Se `criar_job_automaticamente = false`, não crie Jobs ou agendamentos.
- Se `criar_catalogo_ou_esquema = false`, não crie catálogos, esquemas, volumes ou tabelas.
- Não crie recursos persistentes sem identificar catálogo, esquema, volume e permissões aprovados.
- Não persista dados em produção sem autorização.

### 9. Relatório obrigatório

Ao terminar, informe:

1. repositório, branch e commit utilizados;
2. modo de aplicação do código;
3. arquivos aplicados, ignorados e pendentes;
4. pasta e arquivos de consultas utilizados;
5. fontes/repositórios selecionados e quais foram efetivamente consultados;
6. bibliotecas instaladas e versões;
7. validações e testes executados;
8. contagens por consulta e fonte, se a busca tiver sido autorizada;
9. arquivos/tabelas gerados e localização;
10. erros, limitações e ações não executadas devido aos sinalizadores.

Não invente resultados, metadados ou contagens. Não execute busca definitiva nem tome decisões acadêmicas de elegibilidade.

---

## Pedidos curtos após a configuração

**Aplicar a pasta completa, sem executar buscas**

> Leia AGENTS.md e implantacao_databricks.yaml. Disponibilize toda a pasta do RSL Research Toolkit no Workspace, respeitando incluir e excluir. Não execute notebooks, Jobs nem buscas. Valide os arquivos e reporte o que foi aplicado.

**Aplicar somente arquivos selecionados**

> Leia implantacao_databricks.yaml e aplique somente os arquivos listados em arquivos_selecionados. Não altere outras pastas nem notebooks.

**Executar todos os arquivos de consultas de uma pasta**

> Configure selecao.yaml para executar todos os arquivos YAML da pasta config/consultas, sem incluir subpastas. Use as fontes de busca selecionadas em selecao.yaml, na seção execucao.fontes. Liste os arquivos, consultas e fontes, valide a configuração e aguarde minha autorização para executar o piloto.

**Executar somente alguns grupos de consulta**

> Configure selecao.yaml para executar somente 01_tar_e_aprendizagem.yaml e 04_letramento_em_ia.yaml. Não altere as expressões. Valide a configuração e apresente o plano sem iniciar buscas.

**Pesquisar apenas em uma fonte**

> Em selecao.yaml, selecione somente ERIC em execucao.fontes.fontes_selecionadas e mantenha usar_todas_as_fontes_automaticas_habilitadas como false. Confirme que ERIC está habilitada em fontes.yaml. Não inicie a coleta antes de apresentar a configuração efetiva.

**Pesquisar em todas as fontes automáticas habilitadas**

> Em `selecao.yaml`, altere `execucao.fontes.usar_todas_as_fontes_automaticas_habilitadas` para true. Liste os conectores diretos que estão habilitados. Não inclua fontes que só aceitam importação RIS/CSV e não inicie a busca antes de mostrar o plano.
