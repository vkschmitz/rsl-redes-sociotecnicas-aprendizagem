# Megazord — automação da revisão de literatura

O Megazord é o motor de apoio à revisão bibliográfica do repositório. Foi concebido para executar consultas em fontes com API disponível, importar exportações de outras bases, preservar resultados brutos, normalizar metadados com Pandas, identificar possíveis duplicidades com scikit-learn e produzir arquivos para revisão humana.

## O que esta versão oferece

- Busca programática no OpenAlex e no ERIC.
- Consulta pontual ao Crossref por DOI para conferência de metadados.
- Importação de arquivos RIS e CSV exportados de outras bases.
- Organização das consultas em arquivos YAML por tema.
- Seleção de todos os arquivos de uma pasta, somente arquivos escolhidos ou um arquivo único.
- Seleção de fontes bibliográficas por configuração ou parâmetro de execução.
- Normalização de metadados, identificação de duplicidades candidatas e exportação RIS/CSV.
- Notebooks e guias reutilizáveis para Databricks e Genie Code.

## Fontes e limites de automação

A busca direta por API está implementada nesta versão para OpenAlex e ERIC.

O Crossref é usado para enriquecimento pontual por DOI, não como substituto de uma base bibliográfica multidisciplinar.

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

Execute os comandos a partir da pasta `megazord`.

## Três configurações, três responsabilidades

| Arquivo | Responsabilidade |
|---|---|
| `config/implantacao_databricks.yaml` | Quais arquivos do pacote serão aplicados ao Workspace e quais fontes acadêmicas serão pesquisadas |
| `config/fontes.yaml` | Quais conectores estão disponíveis e habilitados |
| `config/selecao.yaml` | Quais arquivos de consultas serão lidos: todos de uma pasta, arquivos escolhidos ou um único arquivo |
| `config/consultas/` | Arquivos YAML com os grupos temáticos de consulta |

Não confunda a aplicação/sincronização do código com a seleção das consultas ou das fontes bibliográficas.

## Validar a configuração

~~~bash
megazord validar --selecao config/selecao.yaml --implantacao-config config/implantacao_databricks.yaml
~~~

## Executar todos os arquivos de uma pasta

~~~bash
megazord buscar --selecao config/selecao.yaml --implantacao-config config/implantacao_databricks.yaml --pasta-consultas config/consultas --todos-consultas-da-pasta --fontes openalex,eric --limite 20
~~~

## Executar arquivos específicos

~~~bash
megazord buscar --selecao config/selecao.yaml --implantacao-config config/implantacao_databricks.yaml --pasta-consultas config/consultas --arquivos-consulta 01_tar_e_aprendizagem.yaml,04_letramento_em_ia.yaml --fontes eric --limite 20
~~~

## Selecionar fontes bibliográficas

A seleção por padrão fica em `config/implantacao_databricks.yaml`:

~~~yaml
buscas:
  usar_todas_as_fontes_automaticas_habilitadas: false
  fontes_selecionadas:
    - "openalex"
    - "eric"
  limite_por_consulta_e_fonte: 20
~~~

Para utilizar todas as fontes com conector automático habilitadas em `config/fontes.yaml`, altere `usar_todas_as_fontes_automaticas_habilitadas` para `true`, ou execute:

~~~bash
megazord buscar --todas-fontes-automaticas --limite 20
~~~

Os parâmetros `--fontes` e `--todas-fontes-automaticas` substituem a seleção do arquivo de implantação somente naquela execução.

## Importar exportações de outras bases

~~~bash
megazord importar-ris --arquivo caminho/para/exportacao.ris --fonte scopus --saida dados/importados
megazord importar-csv --arquivo caminho/para/exportacao.csv --fonte scielo --saida dados/importados
~~~

A origem declarada em `--fonte` será preservada como proveniência do registro.

## Aplicar no Databricks

Comece por estes documentos:

- [Guia de uso do Megazord no Databricks](docs/guia_databricks_para_outras_pessoas.md)
- [Prompt reutilizável para Genie Code](docs/prompt_genie_code.md)
- [Configuração de aplicação, fontes e segurança](config/implantacao_databricks.yaml)
- [Configuração de seleção das consultas](config/selecao.yaml)

O arquivo `AGENTS.md` na raiz contém instruções permanentes para que o Genie Code leia as configurações e respeite o escopo definido.

## Saídas

Cada execução gera uma pasta identificada por data e hora, contendo:

- resultados brutos em JSONL;
- registros normalizados em CSV;
- candidatos a duplicidade em CSV;
- referências RIS;
- diário de busca;
- erros por fonte e consulta;
- resumo da execução.

Os registros originais não são apagados quando se identificam duplicidades. A similaridade textual gera candidatos para conferência humana, não decisões automáticas de exclusão.

## Testes

Na pasta `megazord`:

~~~bash
pytest
~~~

O fluxo de integração contínua executa testes automatizados em pull requests e em alterações na branch principal.

## Integridade da pesquisa

- Nenhuma chave de API deve ser armazenada no Git.
- Respeite limites, políticas, credenciais e licenças das fontes.
- Não contorne autenticação, paywall, CAPTCHA ou limites de uso.
- Não publique PDFs protegidos.
- Resultados recuperados não são estudos incluídos.
- A elegibilidade final permanece sob decisão da pesquisadora.
- Não invente DOI, autoria, resumo, periódico, ano ou contagens.
