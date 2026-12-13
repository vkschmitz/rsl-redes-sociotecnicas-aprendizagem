# 05. Fontes de informação

## 1. Bases bibliográficas e fontes de registros

A seleção das fontes deve ser justificada por cobertura temática, geográfica, documental e pela capacidade de recuperar estudos pertinentes. As expressões serão adaptadas à sintaxe de cada provedor. A execução em uma interface agregadora não substitui o registro das bases efetivamente consultadas.

| Fonte | Natureza | Cobertura útil | Forma de acesso prevista |
|---|---|---|---|
| Scopus | Base bibliográfica multidisciplinar | Educação, Ciências Sociais, Administração, Ciência da Informação e tecnologia | Busca na plataforma e exportação RIS/CSV; API condicionada a credenciais e licença |
| ERIC | Base bibliográfica especializada em Educação | Aprendizagem, formação, educação profissional e tecnologia educacional | API pública para busca programática |
| SciELO | Rede/coleção de periódicos científicos | Produção científica latino-americana e publicações em português, espanhol e inglês | Busca na interface; exportação ou API conforme disponibilidade |
| BDTD | Biblioteca digital agregadora de teses e dissertações | Produção brasileira de pós-graduação | Busca na interface e importação de metadados/exportações |
| RCAAP | Agregador de repositórios científicos | Produção científica e teses/dissertações portuguesas | Busca no portal; API documentada e interoperabilidade sujeitas à validação do esquema |
| Web of Science | Base bibliográfica e índice de citações | Cobertura multidisciplinar e rastreamento de citações | Busca e exportação; API condicionada ao produto e à licença |
| Catálogo de Teses e Dissertações CAPES | Catálogo de produção da pós-graduação brasileira | Teses e dissertações | Busca na interface e importação de registros |

## 2. Fontes abertas de descoberta e enriquecimento

| Fonte | Papel no projeto | Limite metodológico |
|---|---|---|
| OpenAlex | Busca automatizada de trabalhos acadêmicos por API | Cobertura e indexação próprias; não substitui Scopus ou ERIC |
| Crossref | Consulta e validação de metadados por DOI | Repositório de metadados depositados; não equivale a uma base de busca exaustiva |
| Semantic Scholar | Possível descoberta suplementar e relações de citação | Cobertura, API e limites devem ser avaliados antes de inclusão no protocolo |

A busca estruturada será realizada nas fontes bibliográficas selecionadas. Serviços de metadados e descoberta suplementar terão papel explicitamente documentado, sem substituir as bases escolhidas.

## 3. Estratégia de cobertura geográfica

A revisão será conduzida em fontes internacionais e regionais. Brasil, Portugal e Estados Unidos são recortes de interesse para explorar a produção, mas não constituem filtros obrigatórios de inclusão, a menos que essa delimitação seja justificada e aprovada no protocolo.

País de afiliação, país do estudo e país de publicação são dimensões diferentes e devem ser registrados separadamente quando os metadados permitirem.

## 4. Estratégia de automação

A automação será progressiva e respeitará documentação, credenciais, licenças, políticas de uso e limites de cada fonte.

### Conectores implementados na primeira versão

- **OpenAlex:** consulta automatizada ao endpoint de trabalhos, com suporte a paginação e registro dos parâmetros enviados.
- **ERIC:** consulta automatizada à API de pesquisa, com paginação por início e quantidade de registros.
- **Crossref:** consulta de metadados de um DOI para enriquecimento e validação bibliográfica; não será contabilizado como busca principal no MVP.
- **RIS/CSV:** importação de exportações bibliográficas realizadas nas interfaces de Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES, conforme os formatos disponibilizados por cada fonte.

### Conectores ainda não homologados

A automação direta de SciELO, BDTD, RCAAP, Scopus e Web of Science permanece condicionada à validação dos endpoints, dos campos de busca, dos formatos de resposta, das licenças e das credenciais. Até essa validação, os registros dessas fontes serão importados por exportação bibliográfica ou procedimento documentado.

Não utilizar raspagem não autorizada, contorno de autenticação, CAPTCHA, paywall ou limites de uso. Não armazenar PDFs protegidos em repositório público.

## 5. Registro de proveniência

Cada registro deve manter:

- fonte de origem;
- identificador atribuído pela fonte;
- consulta e identificador da consulta;
- data e hora da recuperação;
- parâmetros enviados;
- total informado pelo provedor;
- quantidade efetivamente recuperada;
- arquivo de exportação ou resposta original;
- transformações aplicadas;
- vínculo com o registro normalizado.

A mesma publicação pode ser recuperada por várias fontes. A deduplicação não deve apagar a proveniência: todas as origens precisam permanecer registradas.

## 6. Observações metodológicas

1. Não somar diretamente totais de fontes diferentes sem deduplicação.
2. Não interpretar ausência de resultados em uma fonte como ausência de produção científica.
3. Registrar limites de paginação e resultados truncados.
4. Distinguir bases bibliográficas, agregadores de repositórios, serviços de metadados e estratégias de rastreamento de citações.
5. Validar a cobertura das fontes com estudos-sentinela.
6. Documentar indisponibilidades, falhas, mudanças de interface e limitações de acesso.
