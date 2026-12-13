# Instruções do projeto para Genie Code

Estas instruções orientam o Genie Code quando trabalhar neste repositório.

## Contexto do projeto

- Projeto de pesquisa acadêmica em português.
- Documentação, comentários novos, mensagens e nomes de artefatos em português sempre que possível.
- Preserve a descrição do repositório: "Revisão Sistemática de Literatura, utilizando bibliotecas Pandas e o scikit-learn, ambas de código aberto."
- Teoria Ator-Rede é o eixo teórico central; Semiótica é complementar.
- Não introduza ferramentas ou fontes de busca não selecionadas pela pesquisadora.
- Não substitua a descrição About do GitHub.

## Arquivos de configuração: não confundir suas funções

1. `megazord/config/implantacao_databricks.yaml`: define qual pasta/arquivos do projeto serão sincronizados ou aplicados no Databricks Workspace.
2. `megazord/config/selecao.yaml`: define quais arquivos de consultas serão lidos, se a seleção abrange todos os YAML de uma pasta ou somente arquivos escolhidos e quais fontes bibliográficas serão consultadas.
3. `megazord/config/fontes.yaml`: define os conectores e se estão habilitados.
4. `megazord/config/consultas/`: contém os grupos temáticos de consultas bibliográficas.

## Antes de aplicar código no Databricks

1. Leia `megazord/config/implantacao_databricks.yaml`.
2. Leia `megazord/docs/guia_databricks_para_outras_pessoas.md`.
3. Leia também `megazord/docs/guia_databricks_genie_code.md` para entender seleção de consultas e fontes.
4. Identifique `implantacao.modo`, `pasta_codigo`, `pasta_destino_workspace`, `incluir`, `excluir` e `arquivos_selecionados`.
5. Se o modo for `pasta_completa`, considere todos os arquivos incluídos da pasta configurada, respeitando integralmente as exclusões.
6. Se o modo for `arquivos_selecionados`, aplique somente os caminhos explicitamente listados.
7. Não presuma que aplicar/sincronizar arquivos significa executar notebooks.
8. Respeite `executar_notebooks_apos_aplicar`, `criar_job_automaticamente`, `executar_buscas_apos_implantar` e `criar_catalogo_ou_esquema`. Se estiverem false, não faça essas ações.
9. Não crie catálogo, esquema, volume, tabela, Job ou segredo sem configuração e autorização explícitas.
10. Nunca insira tokens, chaves ou credenciais em notebooks, YAML, logs ou Git.

## Seleção de consultas e fontes

- Leia `megazord/config/selecao.yaml` antes de planejar qualquer busca.
- O modo `todas_da_pasta` carrega todos os arquivos YAML da pasta configurada, em ordem alfabética.
- O modo `arquivos_selecionados` carrega somente os arquivos listados.
- O modo `arquivo_unico` utiliza o arquivo único configurado.
- A opção `incluir_subpastas` controla a varredura recursiva.
- As fontes selecionadas precisam estar habilitadas em `megazord/config/fontes.yaml`.
- Nesta versão, busca direta por API está implementada para OpenAlex e ERIC.
- Crossref é usado para enriquecimento pontual de DOI, não como busca principal.
- Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES entram por RIS/CSV até homologação de conectores diretos.
- Nunca afirme que uma fonte foi pesquisada quando apenas estiver habilitada ou configurada.
- Preserve consulta lógica, adaptação enviada à API, data, parâmetros, total informado, total recuperado e erros.

## Integridade da pesquisa

- Não invente referências, DOI, títulos, autores, resultados ou contagens.
- Não decida inclusão/exclusão final com IA.
- Não apague registros originais ao deduplicar.
- Trate similaridade textual como candidato à conferência humana.
- Registre alterações no protocolo e justifique mudanças metodológicas.
- Não execute busca principal sem autorização explícita da pesquisadora.
