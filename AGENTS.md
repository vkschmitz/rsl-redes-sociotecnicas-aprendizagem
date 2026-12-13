# Instruções do projeto para Genie Code

Estas instruções orientam o Genie Code quando trabalhar neste repositório e no Databricks Workspace.

## Contexto

- Projeto de pesquisa acadêmica em português.
- A documentação, os comentários novos, as mensagens e os nomes de artefatos devem permanecer em português sempre que possível.
- A descrição About do repositório deve ser preservada literalmente: "Revisão Sistemática de Literatura, utilizando bibliotecas Pandas e o scikit-learn, ambas de código aberto."
- O eixo teórico central é a Teoria Ator-Rede; a Semiótica é complementar.
- Não introduzir novas fontes de busca sem justificativa e autorização da pesquisadora.

## Arquivos de configuração e suas responsabilidades

1. `megazord/config/implantacao_databricks.yaml`: controla a pasta/código aplicado ao Workspace, os sinalizadores operacionais e as fontes bibliográficas selecionadas.
2. `megazord/config/fontes.yaml`: descreve conectores disponíveis, estado habilitado, endpoints e limitações.
3. `megazord/config/selecao.yaml`: controla quais arquivos de consulta serão executados, inclusive todos os YAML de uma pasta ou apenas arquivos selecionados.
4. `megazord/config/consultas/`: contém grupos de consultas separados por eixo temático.

Não confundir:
- `implantacao.modo`: seleciona quais arquivos de código/documentação serão disponibilizados no Workspace.
- `execucao.consultas.modo`: seleciona quais arquivos de consulta bibliográfica serão executados.
- `buscas.fontes_selecionadas`: escolhe quais fontes acadêmicas serão consultadas.

## Antes de aplicar código no Databricks

1. Leia `megazord/config/implantacao_databricks.yaml`.
2. Leia `megazord/config/fontes.yaml`.
3. Leia `megazord/config/selecao.yaml`.
4. Leia `megazord/docs/guia_databricks_para_outras_pessoas.md` e `megazord/docs/prompt_genie_code.md`.
5. Identifique `implantacao.modo`, `pasta_codigo`, `pasta_destino_workspace`, `incluir`, `excluir` e `arquivos_selecionados`.
6. Se o modo for `pasta_completa` e `aplicar_toda_a_pasta = true`, considere todos os arquivos elegíveis da pasta configurada, respeitando as exclusões.
7. Se o modo for `arquivos_selecionados`, aplique somente os caminhos explicitamente listados.
8. Não presumir que aplicar/sincronizar arquivos significa executar notebooks ou realizar buscas.
9. Respeite `executar_notebooks_apos_aplicar`, `criar_job_automaticamente`, `executar_buscas_apos_implantar` e `criar_catalogo_ou_esquema`.
10. Não criar catálogo, esquema, volume, tabela, Job ou segredo sem configuração e autorização explícitas.
11. Não inserir tokens, chaves ou credenciais em notebooks, YAML, logs ou Git.

## Seleção de consultas

- Leia `execucao.consultas` em `megazord/config/selecao.yaml`.
- `todas_da_pasta`: carregar todos os arquivos YAML da pasta indicada; incluir subpastas somente quando o sinalizador estiver true.
- `arquivos_selecionados`: carregar exclusivamente os nomes/caminhos listados.
- `arquivo_unico`: carregar somente o caminho configurado.
- Validar existência dos arquivos e unicidade dos identificadores de consulta.
- Preservar as expressões de busca; alterações exigem proposta e autorização.
- Registrar a lista efetiva de arquivos utilizados em cada execução.

## Seleção de fontes

- A seleção de execução é definida por `buscas.fontes_selecionadas` em `megazord/config/implantacao_databricks.yaml`.
- `buscas.usar_todas_as_fontes_automaticas_habilitadas = true` significa usar todos os conectores diretos que estejam habilitados e implementados.
- A disponibilidade técnica é verificada em `megazord/config/fontes.yaml`.
- Nesta versão, a busca por API está implementada somente para OpenAlex e ERIC.
- Crossref serve para enriquecimento pontual por DOI, não como busca principal.
- Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES entram por exportações bibliográficas RIS/CSV até que seus conectores diretos sejam homologados.
- Nunca afirmar que uma fonte foi pesquisada quando apenas foi habilitada, selecionada ou configurada.
- Preservar consulta lógica, adaptação enviada à API, data, parâmetros, total informado, total recuperado, erros e proveniência.

## Integridade da pesquisa

- Não inventar referências, DOI, títulos, autores, resultados ou contagens.
- Não decidir inclusão/exclusão final com IA.
- Não apagar registros originais ao deduplicar.
- Tratar similaridade textual como candidato à conferência humana.
- Registrar alterações no protocolo e justificar mudanças metodológicas.
- Não executar buscas principais sem autorização explícita e validação do protocolo.
