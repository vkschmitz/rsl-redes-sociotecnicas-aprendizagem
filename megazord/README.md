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

## O que ainda não está automatizado

Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES ainda não possuem conector de busca direta homologado neste projeto. Nesta versão, os registros dessas fontes entram por arquivos RIS/CSV exportados das interfaces oficiais. A automação direta só será ativada depois de validar endpoint, sintaxe, paginação, cobertura, credenciais e termos de uso.

O Crossref é usado para enriquecimento por DOI, não como substituto de uma base bibliográfica multidisciplinar.

## Instalação local

Requisitos: Python 3.10 ou superior.

~~~bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate
pip install -e ".[dev]"
~~~

## Validar a configuração

~~~bash
megazord validar --consultas config/consultas.yaml --fontes config/fontes.yaml
~~~

## Executar uma busca-piloto

~~~bash
megazord buscar --consultas config/consultas.yaml --fontes config/fontes.yaml --saida dados/execucoes --limite 100
~~~

O limite é aplicado por combinação de consulta e fonte. A busca-piloto não deve ser tratada como execução definitiva da revisão.

## Importar exportações de outras bases

~~~bash
megazord importar-ris --arquivo caminho/para/exportacao.ris --fonte scopus --saida dados/importados
megazord importar-csv --arquivo caminho/para/exportacao.csv --fonte scielo --saida dados/importados
~~~

Fontes aceitas como rótulo de proveniência incluem Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES. O rótulo informa a origem declarada da exportação; não valida por si só o conteúdo do arquivo.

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

~~~bash
pytest
~~~

## Uso no Databricks

1. Adicione o repositório como Git Folder no workspace.
2. Abra os notebooks em notebooks/databricks.
3. Configure um Volume Unity Catalog para as saídas.
4. Execute primeiro o notebook de validação.
5. Execute a busca-piloto com limite reduzido.
6. Revise contagens, logs e arquivos gerados.
7. Persista tabelas somente depois de validar catálogo, esquema, volume e permissões.

A implantação de um Lakeflow Job deve ocorrer depois da primeira execução manual bem-sucedida.

## Integridade

- Nenhuma chave de API deve ser armazenada no Git.
- As APIs são chamadas com limites, timeout e tentativas controladas.
- Falhas de uma fonte não apagam resultados de outras.
- A consulta efetivamente enviada ao provedor é preservada no diário.
- Resultados recuperados não são sinônimos de estudos incluídos.
- A elegibilidade final permanece sob decisão da pesquisadora.
- Não são baixados textos completos protegidos nem contornados paywalls.
- Não se inventam DOI, autoria, resumo, periódico ou ano.
