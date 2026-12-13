# Instruções do projeto para Genie Code

Estas instruções orientam o Genie Code quando trabalhar neste repositório.

## Contexto

- Projeto de pesquisa acadêmica em português.
- A documentação, os comentários novos, as mensagens e os nomes de artefatos devem permanecer em português sempre que possível.
- A descrição do repositório deve ser preservada: "Revisão Sistemática de Literatura, utilizando bibliotecas Pandas e o scikit-learn, ambas de código aberto."
- O eixo teórico central é a Teoria Ator-Rede; a Semiótica é complementar.
- Não introduzir ferramentas de busca que a pesquisadora não selecionou.

## Antes de aplicar código no Databricks

1. Leia `megazord/config/implantacao_databricks.yaml`.
2. Leia `megazord/docs/guia_databricks_para_outras_pessoas.md`.
3. Identifique `implantacao.modo`, `pasta_codigo`, `pasta_destino_workspace`, `incluir`, `excluir` e `arquivos_selecionados`.
4. Se o modo for `pasta_completa`, considere todos os arquivos da pasta configurada, respeitando a lista de exclusões.
5. Se o modo for `arquivos_selecionados`, aplique somente os caminhos explicitamente listados.
6. Não presumir que aplicar/sincronizar arquivos significa executar notebooks.
7. Respeite `executar_notebooks_apos_aplicar`, `criar_job_automaticamente` e `executar_buscas_apos_implantar`. Se estiverem false, não faça essas ações.
8. Não criar catálogo, esquema, volume, tabela, Job ou segredo sem configuração e autorização explícitas.
9. Não inserir tokens, chaves ou credenciais em notebooks, YAML, logs ou Git.
10. Antes de rodar uma busca, confira fontes habilitadas em `megazord/config/fontes.yaml` e a seleção em `megazord/config/implantacao_databricks.yaml`.

## Seleção de fontes

- Nesta versão, a busca por API está implementada somente para OpenAlex e ERIC.
- Crossref serve para enriquecimento pontual por DOI, não como busca principal.
- Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES entram por exportações bibliográficas RIS/CSV até que seus conectores diretos sejam homologados.
- Nunca afirmar que uma fonte foi pesquisada quando apenas foi habilitada ou configurada.
- Preservar consulta lógica, adaptação enviada à API, data, parâmetros, total informado, total recuperado e erros.

## Integridade da pesquisa

- Não inventar referências, DOI, títulos, autores, resultados ou contagens.
- Não decidir inclusão/exclusão final com IA.
- Não apagar registros originais ao deduplicar.
- Tratar similaridade textual como candidato à conferência humana.
- Registrar alterações no protocolo e justificar mudanças metodológicas.
