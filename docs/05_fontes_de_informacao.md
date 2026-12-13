# 05. Fontes de informação

## 1. Fontes prioritárias para avaliação

| Fonte | Cobertura útil | Acesso/automação | Papel proposto |
|---|---|---|---|
| Scopus | Multidisciplinar, citações e metadados | Acesso institucional e API sujeitos a licença | Fonte prioritária, se houver acesso |
| Web of Science | Multidisciplinar, índices de citação | Acesso institucional e API sujeitos a licença | Fonte prioritária, se houver acesso |
| ERIC | Educação e pesquisa educacional | Pesquisa pública; opções de exportação variam | Fonte central para educação |
| SciELO | Produção científica, especialmente América Latina | Pesquisa e acesso aberto; recursos variam | Fonte central para produção regional |
| RCAAP | Repositórios científicos de Portugal | Acesso aberto e serviços variáveis | Complementar para Portugal |
| OpenAlex | Catálogo aberto de trabalhos, autores e fontes | API pública com limites e políticas próprias | Fonte aberta e enriquecimento |
| Crossref | Metadados de publicações e DOI | API pública com boas práticas de uso | Enriquecimento e validação |
| Semantic Scholar | Literatura científica e citações | API com limites e cobertura variável | Fonte complementar |
| Google Scholar | Ampla descoberta, cobertura heterogênea | Não oferece API pública oficial geral para extração sistemática | Busca manual complementar, sem raspagem não autorizada |

## 2. Estratégia geográfica

A cobertura internacional não deve ser reduzida a uma amostra de países sem justificativa. A busca deve ser feita em fontes internacionais e regionais, registrando país/afiliação quando os metadados permitirem.

Interesse analítico especial: Brasil, Portugal, Estados Unidos, China e Canadá. Essa atenção não deve se converter em filtro obrigatório de inclusão, pois pode excluir contribuições relevantes de outros contextos.

## 3. Recomendações práticas

1. Confirmar acesso institucional a Scopus e Web of Science.
2. Executar buscas nas fontes abertas e educacionais, mesmo se houver bases comerciais.
3. Registrar separadamente consultas em interfaces diferentes.
4. Evitar somar resultados de fontes sem antes deduplicar.
5. Não interpretar ausência de resultado em uma base como ausência de produção científica.
6. Documentar limitações de idioma, indexação, API e cobertura geográfica.

## 4. Automação e limites

O pipeline deste repositório automatiza tratamento de arquivos exportados, normalização, deduplicação e relatórios. A coleta automática pela API só deverá ser habilitada para fontes cuja documentação, credenciais, licença e termos permitam o uso pretendido.

- **OpenAlex:** pode apoiar coleta e enriquecimento por API; respeitar limites, atribuição e política vigente.
- **Crossref:** útil para validar DOI e metadados; não é índice completo de conteúdo científico.
- **Semantic Scholar:** usar API oficial, se disponível para a finalidade e dentro dos limites.
- **Scopus/Web of Science:** integração depende de assinatura, credenciais e autorização.
- **Google Scholar:** não automatizar por raspagem. Usar busca manual e registrar procedimento.

Nenhum robô deve contornar paywalls, autenticação, CAPTCHA, limites ou termos de uso.
