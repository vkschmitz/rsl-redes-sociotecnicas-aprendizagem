# Implantação do RSL Research Toolkit no Databricks

## Objetivo

Executar o motor bibliográfico em um Databricks Workspace, mantendo o código no GitHub, a configuração versionada e os resultados em armazenamento controlado.

## Pré-requisitos

- Acesso ao Databricks Workspace.
- Permissão para adicionar o repositório como Git Folder.
- Compute com conectividade HTTPS para as APIs OpenAlex e ERIC.
- Permissão para gravar em um Volume Unity Catalog ou caminho de armazenamento aprovado.
- Segredos configurados fora do Git, caso futuramente sejam necessárias credenciais.

## Etapa 1 — Adicionar o repositório

1. No Databricks Workspace, abra Workspace.
2. Acesse Git folders.
3. Adicione o repositório https://github.com/vkschmitz/rsl-redes-sociotecnicas-aprendizagem.
4. Selecione a branch feature/rsl_research_toolkit-pesquisa-pt para testar esta entrega.
5. Abra a pasta rsl_research_toolkit.

## Etapa 2 — Preparar o ambiente

Em um notebook Python, instale as dependências:

    %pip install pandas scikit-learn requests PyYAML

Reinicie o interpretador Python se solicitado.

## Etapa 3 — Validar o protocolo

Ajuste o caminho para o Git Folder no workspace e valide a existência dos arquivos YAML de protocolo, consultas e fontes. O notebook 01_validar_configuracao.py faz essa verificação estrutural sem executar buscas.

## Etapa 4 — Executar busca-piloto

Instale o pacote a partir do diretório rsl_research_toolkit ou adicione rsl_research_toolkit/src ao sys.path. Execute a busca-piloto com limite reduzido, por exemplo, 20 registros por fonte e consulta.

Não execute a busca definitiva antes da validação metodológica e da inspeção das consultas efetivamente enviadas às APIs.

## Etapa 5 — Persistir no Unity Catalog

Após validar as saídas, defina explicitamente catálogo, esquema e volume autorizados. Exemplo de estrutura:

- catalogo.esquema.buscas
- catalogo.esquema.registros_brutos
- catalogo.esquema.registros_normalizados
- catalogo.esquema.candidatos_duplicidade
- catalogo.esquema.diario_execucao

Substitua os nomes pelos recursos aprovados no workspace. Não crie recursos em produção sem confirmar permissões e convenções da plataforma.

## Etapa 6 — Orquestrar com Lakeflow Jobs

Depois da primeira execução manual validada, configure tarefas para validar configurações, executar buscas por fonte, normalizar registros, identificar candidatos a duplicidade, persistir resultados e gerar relatório.

Configure parâmetros e permissões pelo workspace. Não inclua tokens ou chaves nas definições versionadas do Job.

## Evidências que devem ser preservadas

- versão do protocolo e hash do commit;
- consulta lógica registrada;
- consulta efetivamente enviada à API;
- parâmetros e filtros;
- data/hora de execução;
- total informado pelo provedor;
- total recuperado;
- erros e interrupções;
- arquivos brutos e normalizados;
- decisões humanas de triagem.

## Limitações conhecidas

Os conectores ERIC e OpenAlex precisam ser validados em ambiente Databricks com busca-piloto. A disponibilidade de rede, os limites de requisição e a estrutura das respostas podem variar. O conector não deve reportar sucesso se a resposta da fonte não puder ser interpretada.
