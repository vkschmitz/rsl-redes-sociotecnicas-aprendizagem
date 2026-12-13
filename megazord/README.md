# Megazord — automação da revisão de literatura

O Megazord é o motor de apoio à revisão bibliográfica do repositório. Foi concebido para executar consultas em fontes com API disponível, importar exportações de outras bases, preservar resultados brutos, normalizar metadados com Pandas, identificar possíveis duplicidades com scikit-learn e produzir arquivos para revisão humana.

## O que esta versão oferece

- Busca programática no OpenAlex e no ERIC.
- Consulta pontual ao Crossref por DOI para conferência de metadados.
- Importação de arquivos RIS e CSV exportados de outras bases.
- Normalização de metadados em uma estrutura comum.
- Identificação de duplicidades exatas por DOI e candidatos por similaridade de título.
- Exportação CSV e RIS para planilhas e Zotero.
- Diário de busca, contagens, erros e proveniência.
- Notebooks de apoio à execução no Databricks.
- Seleção de fontes por arquivo YAML ou por parâmetro de linha de comando.
- Guia reutilizável para aplicar a pasta inteira ou arquivos selecionados no Databricks.
- Prompt para Genie Code, orientado pelo arquivo AGENTS.md.

## O que ainda não está automatizado

Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES ainda não possuem conector de busca direta homologado neste projeto. Nesta versão, seus registros entram por arquivos RIS/CSV exportados das interfaces oficiais. A automação direta só será ativada depois de validar endpoint, sintaxe, paginação, cobertura, credenciais e termos de uso.

O Crossref é usado para enriquecimento por DOI, não como substituto de uma base bibliográfica multidisciplinar.

## Instalação local

Requisitos: Python 3.10 ou superior.

~~~bash
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
source .venv/bin/activate
pip install -e ".[dev]"
~~~

## Validar a configuração

~~~bash
megazord validar --selecao config/selecao.yaml
~~~

## Listar as fontes disponíveis

~~~bash
megazord fontes --config config/fontes.yaml
~~~

O comando diferencia fontes com busca automática disponível de fontes que entram por importação RIS/CSV.

## Selecionar fontes na execução

Somente OpenAlex:

~~~bash
megazord buscar --fontes openalex --limite 20
~~~

Somente ERIC:

~~~bash
megazord buscar --fontes eric --limite 20
~~~

OpenAlex e ERIC:

~~~bash
megazord buscar --fontes openalex,eric --limite 20
~~~

Todas as fontes automáticas habilitadas em `config/fontes.yaml`:

~~~bash
megazord buscar --todas-fontes-automaticas --limite 20
~~~

Também é possível selecionar as fontes editando manualmente o campo `habilitada` no arquivo `config/fontes.yaml`. Quando o parâmetro `--fontes` não é informado, o Megazord utiliza todas as fontes automáticas habilitadas no YAML.

## Seleção de pasta, arquivos e fontes

A seleção padrão está em `config/selecao.yaml`. Use `todas_da_pasta` para ler todos os YAML da pasta definida, `arquivos_selecionados` para ler somente os arquivos indicados ou `arquivo_unico` para usar um único arquivo.

A lista de fontes em `selecionadas` define quais conectores de busca direta serão chamados. Nesta versão, apenas `openalex` e `eric` estão habilitados para consulta direta. Outras bases devem ser importadas por RIS/CSV até a homologação dos conectores.

O modo de seleção também pode ser sobrescrito por parâmetros:

~~~bash
megazord buscar --selecao config/selecao.yaml --pasta-consultas config/consultas --todos-consultas-da-pasta --fontes openalex,eric --limite 20
megazord buscar --selecao config/selecao.yaml --pasta-consultas config/consultas --arquivos-consulta 01_tar_e_aprendizagem.yaml,04_letramento_em_ia.yaml --fontes eric --limite 20
~~~

Veja o [guia Databricks e Genie Code](docs/guia_databricks_genie_code.md) para instruções detalhadas.

## Importar exportações de outras bases

~~~bash
megazord importar-ris --arquivo caminho/para/exportacao.ris --fonte scopus --saida dados/importados
megazord importar-csv --arquivo caminho/para/exportacao.csv --fonte scielo --saida dados/importados
~~~

Fontes aceitas como rótulo de proveniência incluem Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES. O rótulo informa a origem declarada da exportação; não valida por si só o conteúdo do arquivo.

## Aplicar no Databricks

Leia o [guia de implantação para outras pessoas](docs/guia_databricks_para_outras_pessoas.md). A seleção de pasta, arquivos e fontes é feita em `config/implantacao_databricks.yaml`.

- `pasta_completa`: aplica/sincroniza todo o pacote selecionado.
- `arquivos_selecionados`: aplica somente os caminhos listados.
- `fontes_selecionadas`: define quais conectores automáticos serão usados.
- `executar_buscas_apos_implantar`: permanece false por padrão.

O [prompt para Genie Code](docs/prompt_genie_code.md) permite que o assistente leia a configuração e aplique o escopo definido. O arquivo `AGENTS.md` na raiz contém instruções permanentes para esse fluxo.

## Saídas

Cada execução gera uma pasta identificada por data e hora, contendo:

- resultados_brutos.jsonl;
- registros_normalizados.csv;
- candidatos_duplicidade.csv;
- referencias.ris;
- diario_de_busca.csv;
- erros.csv;
- resumo_execucao.json.

Os registros originais não são apagados quando se identificam duplicidades. A similaridade textual gera candidatos para conferência humana, não decisões automáticas de exclusão.

## Testes

Na pasta `megazord`:

~~~bash
pytest
~~~

## Integridade e limitações

- Nenhuma chave de API deve ser armazenada no Git.
- As APIs são chamadas com limites, timeout e tentativas controladas.
- Falhas de uma fonte não apagam resultados de outras.
- A consulta efetivamente enviada ao provedor é preservada no diário.
- Resultados recuperados não são sinônimos de estudos incluídos.
- A elegibilidade final permanece sob decisão da pesquisadora.
- Não são baixados textos completos protegidos nem contornados paywalls.
- Não se inventam DOI, autoria, resumo, periódico ou ano.
