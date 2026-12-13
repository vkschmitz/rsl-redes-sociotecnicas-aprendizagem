# Megazord — automação da revisão de literatura

O Megazord é o motor de apoio à revisão bibliográfica do repositório. Foi concebido para executar consultas em fontes com API disponível, importar exportações de outras bases, preservar resultados brutos, normalizar metadados com Pandas, identificar possíveis duplicidades com scikit-learn e produzir arquivos para revisão humana.

## O que esta versão oferece

- Busca programática no OpenAlex e no ERIC.
- Consulta pontual ao Crossref por DOI para conferência de metadados.
- Importação de arquivos RIS e CSV exportados de outras bases.
- Organização das consultas em arquivos YAML por tema.
- Seleção de todos os arquivos de uma pasta, somente arquivos escolhidos ou um arquivo único.
- Seleção de fontes bibliográficas por YAML ou parâmetro de execução.
- Normalização de metadados, deduplicação candidata e exportação RIS/CSV.
- Notebooks e guias reutilizáveis para Databricks e Genie Code.

## Fontes e limites de automação

A busca direta por API está implementada nesta versão para OpenAlex e ERIC.

O Crossref é usado para enriquecimento pontual por DOI, não como substituto de uma base de busca multidisciplinar.

Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES ainda não possuem conectores de busca direta homologados. Seus resultados devem ser exportados das interfaces oficiais em RIS/CSV e importados no Megazord. A automação direta só será ativada depois de validar endpoint, sintaxe, paginação, cobertura, credenciais e termos de uso.

## Instalação

Requisitos: Python 3.10 ou superior.

~~~bash
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
source .venv/bin/activate
pip install -e ".[dev]"
~~~

## Arquivos de configuração

| Arquivo | Finalidade |
|---|---|
| `config/protocolo.yaml` | Pergunta, desenho metodológico e idioma |
| `config/consultas/` | Arquivos YAML organizados por eixo temático |
| `config/consultas.yaml` | Arquivo único agregado, mantido para compatibilidade |
| `config/fontes.yaml` | Conectores disponíveis e habilitação |
| `config/selecao.yaml` | Modo de seleção das consultas, pasta, arquivos, fontes e limite |
| `config/implantacao_databricks.yaml` | Escopo de aplicação/sincronização de código no Databricks |

**Importante:** `implantacao_databricks.yaml` controla a pasta de código aplicada no Workspace. `selecao.yaml` controla a pasta de consultas e as fontes bibliográficas usadas na busca. São duas configurações diferentes.

## Validar a seleção

~~~bash
megazord validar --selecao config/selecao.yaml --fontes-config config/fontes.yaml
~~~

## Executar todos os arquivos de uma pasta

~~~bash
megazord buscar --selecao config/selecao.yaml --pasta-consultas config/consultas --todos-consultas-da-pasta --fontes openalex,eric --limite 20
~~~

## Executar arquivos específicos

~~~bash
megazord buscar --selecao config/selecao.yaml --pasta-consultas config/consultas --arquivos-consulta 01_tar_e_aprendizagem.yaml,04_letramento_em_ia.yaml --fontes eric --limite 20
~~~

## Utilizar todas as fontes automáticas habilitadas

~~~bash
megazord buscar --todas-fontes-habilitadas --limite 20
~~~

Se `--limite` não for informado, o Megazord utiliza `limite_por_consulta_fonte` definido em `config/selecao.yaml`. O limite é aplicado por combinação de consulta e fonte.

Também é possível alterar manualmente `config/selecao.yaml` e `config/fontes.yaml`. Os parâmetros de linha de comando sobrescrevem a seleção do YAML somente naquela execução e devem ser registrados no diário.

## Importar exportações de outras bases

~~~bash
megazord importar-ris --arquivo caminho/para/exportacao.ris --fonte scopus --saida dados/importados
megazord importar-csv --arquivo caminho/para/exportacao.csv --fonte scielo --saida dados/importados
~~~

A origem declarada no parâmetro `--fonte` será preservada como proveniência do registro.

## Aplicar no Databricks

Comece por estes documentos:

- [Guia de implantação para outras pessoas](docs/guia_databricks_para_outras_pessoas.md)
- [Guia rápido de seleção de consultas e fontes com Genie Code](docs/guia_databricks_genie_code.md)
- [Prompt reutilizável para Genie Code](docs/prompt_genie_code.md)

O arquivo `AGENTS.md` na raiz contém instruções permanentes para que o Genie Code leia as configurações e respeite o escopo definido.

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

## Integridade da pesquisa

- Nenhuma chave de API deve ser armazenada no Git.
- Respeite limites, políticas, credenciais e licenças das fontes.
- Não contorne autenticação, paywall, CAPTCHA ou limites de uso.
- Não publique PDFs protegidos.
- Resultados recuperados não são estudos incluídos.
- A elegibilidade final permanece sob decisão da pesquisadora.
- Não invente DOI, autoria, resumo, periódico, ano ou contagens.
