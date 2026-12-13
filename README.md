# Revisão Sistemática de Literatura: Redes Sociotécnicas de Aprendizagem em Ambientes Corporativos

[![Método](https://img.shields.io/badge/método-RSL%20%7C%20PRISMA%202020-245)](docs/06_protocolo_metodologico.md)
[![Idioma](https://img.shields.io/badge/idioma-português-green)](#)
[![Status](https://img.shields.io/badge/status-protocolo%20em%20desenvolvimento-orange)](#)

## Apresentação

Projeto de revisão sistemática de literatura vinculado à pesquisa de doutorado em Educação **“Redes sociotécnicas de aprendizagem em ambientes corporativos: uma análise a partir da Teoria Ator-Rede”**.

A revisão investiga como a aprendizagem em ambientes corporativos é constituída por associações entre pessoas, tecnologias, dados, artefatos, práticas e arranjos organizacionais.

**Eixo teórico central:** Teoria Ator-Rede (TAR).  
**Lente complementar:** Semiótica, mobilizada para aprofundar a análise dos processos de significação e mediação, sem substituir ou equiparar o papel estruturante da TAR.

> Este repositório contém o protocolo e a infraestrutura de pesquisa. Nenhum resultado de busca, número de estudos, seleção ou síntese deve ser considerado produzido até que os procedimentos sejam executados, registrados e auditados.

## Descrição do repositório

Revisão Sistemática de Literatura, utilizando bibliotecas Pandas e o scikit-learn, ambas de código aberto.

## Pergunta orientadora provisória

Como a literatura científica descreve a constituição, a mediação e a estabilização de redes sociotécnicas de aprendizagem em ambientes corporativos, considerando as relações entre atores humanos, tecnologias digitais, dados e práticas organizacionais?

A pergunta é provisória e deverá ser validada com a orientação acadêmica antes da busca definitiva.

## Objetivos

1. Identificar como a literatura conceitua aprendizagem em ambientes corporativos sob perspectivas sociotécnicas.
2. Examinar como atores humanos e não humanos participam da organização e mediação da aprendizagem.
3. Mapear tecnologias, dados, plataformas, artefatos e práticas descritos nos estudos.
4. Analisar aproximações e tensões entre TAR, aprendizagem organizacional, educação corporativa e ecossistemas digitais de aprendizagem.
5. Identificar lacunas teóricas, metodológicas e empíricas relevantes para a pesquisa de doutorado.

## Organização do repositório

| Caminho | Conteúdo |
|---|---|
| `docs/` | Protocolo, pergunta, critérios, buscas, triagem, extração e cronograma |
| `dados/brutos/` | Exportações originais das bases, preservadas sem edição |
| `dados/processados/` | Arquivos normalizados, deduplicados e preparados para análise |
| `dados/modelos/` | Modelos vazios de planilhas e formulários |
| `src/` | Rotinas de processamento e auditoria existentes |
| `testes/` | Testes automatizados |
| `registros/` | Diário de decisões e histórico de execução |
| `rsl_research_toolkit/` | Motor automatizado de busca, processamento e integração com Databricks |

## Fluxo de trabalho

1. Validar pergunta, escopo e protocolo.
2. Congelar e versionar as estratégias de busca.
3. Executar buscas nas fontes selecionadas e registrar data, consulta e total recuperado.
4. Exportar os registros e preservar os arquivos originais.
5. Normalizar metadados e deduplicar com trilha de auditoria.
6. Realizar triagem por título/resumo e texto completo, registrando motivos de exclusão.
7. Extrair dados dos estudos incluídos.
8. Avaliar qualidade e limitações metodológicas, de acordo com o tipo de estudo.
9. Sintetizar os achados e preencher o fluxo PRISMA aplicável ao desenho final.
10. Revisar referências e citações conforme normas ABNT vigentes.

## Princípios de integridade

- Não inventar referências, DOI, resultados, amostras ou contagens.
- Não tratar resultados de busca como estudos incluídos.
- Preservar exportações originais e registrar transformações.
- Registrar consultas exatamente como executadas, com data e fonte.
- Separar decisões metodológicas planejadas de decisões efetivamente realizadas.
- Sinalizar limitações de acesso, cobertura, idioma e viés de indexação.
- Não aplicar classificação automática como decisão final de inclusão ou exclusão.
- Manter TAR como eixo teórico principal e semiótica como lente complementar.

## RSL Research Toolkit — automação da revisão

O RSL Research Toolkit acrescenta um fluxo em Python, com Pandas e scikit-learn, para executar buscas em fontes com API disponível, importar exportações bibliográficas, preservar os resultados brutos, normalizar metadados, identificar possíveis duplicidades e preparar arquivos para triagem humana.

- [Documentação do RSL Research Toolkit](rsl_research_toolkit/README.md)
- [Protocolo metodológico da automação](rsl_research_toolkit/config/protocolo.yaml)
- [Consultas por eixo temático](rsl_research_toolkit/config/consultas/)
- [Fontes e conectores disponíveis](rsl_research_toolkit/config/fontes.yaml)
- [Seleção de consultas e fontes](rsl_research_toolkit/config/selecao.yaml)
- [Configuração de implantação Databricks](rsl_research_toolkit/config/implantacao_databricks.yaml)
- [Guia de implantação para outras pessoas](rsl_research_toolkit/docs/guia_databricks_para_outras_pessoas.md)
- [Guia de seleção com Genie Code](rsl_research_toolkit/docs/guia_databricks_para_outras_pessoas.md)
- [Prompt reutilizável para Genie Code](rsl_research_toolkit/docs/prompt_genie_code.md)

A primeira versão automatiza consultas nas APIs do OpenAlex e ERIC, permite consulta de metadados por DOI no Crossref e importa arquivos RIS/CSV exportados de outras bases. Não realiza raspagem de páginas, não contorna autenticação e não baixa textos protegidos.

## Como começar

Leia, nesta ordem:

1. [Plano de pesquisa](docs/00_plano_de_pesquisa.md)
2. [Protocolo metodológico](docs/01_protocolo_metodologico.md)
3. [Pergunta e objetivos](docs/02_pergunta_e_objetivos.md)
4. [Critérios de elegibilidade](docs/03_criterios_elegibilidade.md)
5. [Estratégia de busca](docs/04_estrategia_de_busca.md)
6. [Fontes de informação](docs/05_fontes_de_informacao.md)
7. [Triagem e PRISMA](docs/06_triagem_prisma.md)
8. [Matriz de extração](docs/07_matriz_extracao.md)
9. [Avaliação crítica](docs/08_avaliacao_critica.md)
10. [Plano de síntese](docs/09_plano_sintese.md)
11. [Referências e ABNT](docs/10_referencias_abnt.md)
12. [Cronograma](docs/11_cronograma.md)

## Execução local

Requisitos do projeto original: Python 3.10 ou superior.

~~~bash
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
source .venv/bin/activate
pip install -r requirements.txt
python -m src.auditar_registros --ajuda
~~~

Para executar a automação, consulte [RSL Research Toolkit — instalação e uso](rsl_research_toolkit/README.md).

## Status

**Fase atual:** estruturação e validação do protocolo e do motor inicial de automação.  
**Próximo marco:** validar a pergunta, os critérios e as fontes com a orientação acadêmica; depois realizar uma busca-piloto controlada.  
**Horizonte de pesquisa:** conclusão prevista para agosto de 2027.

## Licença e uso

Repositório de pesquisa acadêmica. A licença de código e a política de compartilhamento dos dados bibliográficos deverão respeitar os termos das bases consultadas e as condições de redistribuição dos metadados.
