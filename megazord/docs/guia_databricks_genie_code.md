# Guia de uso no Databricks e no Genie Code

Este guia permite que outras pessoas utilizem o Megazord em seus próprios workspaces Databricks, escolham quais grupos de consultas executar e selecionem quais fontes bibliográficas serão consultadas.

O repositório mantém os arquivos de configuração em português. Os termos acadêmicos em inglês permanecem nas consultas porque são descritores efetivamente usados na literatura internacional.

## 1. O que o projeto faz

O Megazord organiza quatro operações:

1. **Executar consultas:** chama fontes com API habilitada e recupera metadados bibliográficos.
2. **Importar resultados:** recebe arquivos RIS e CSV exportados de bases que ainda não têm conector direto homologado.
3. **Tratar registros:** normaliza campos, preserva proveniência e identifica possíveis duplicidades.
4. **Preparar a triagem:** gera arquivos CSV e RIS para conferência humana, Zotero e ferramentas de triagem.

Pandas é utilizado para organizar os registros e scikit-learn para sugerir duplicidades por similaridade textual. Similaridade é apenas um alerta: o sistema não elimina registros automaticamente nem decide a inclusão na revisão.

## 2. Adicionar o repositório ao Databricks

1. Abra o workspace Databricks.
2. Entre em **Workspace > Git folders**.
3. Adicione o endereço do repositório:
   `https://github.com/vkschmitz/rsl-redes-sociotecnicas-aprendizagem`.
4. Escolha a branch que contém a implementação aprovada.
5. Abra a pasta `megazord`.
6. Confira a documentação, o protocolo e a configuração antes de executar qualquer busca.

O usuário precisa ter permissão para acessar o repositório e criar ou atualizar Git Folders no workspace.

## 3. Preparar o ambiente

Em um notebook Python no Databricks, instale as dependências:

~~~python
%pip install pandas scikit-learn requests PyYAML
~~~

Reinicie o interpretador Python quando solicitado pelo ambiente.

O código pode ser executado a partir do Git Folder. Ajuste o caminho da pasta conforme a localização real no workspace.

## 4. Selecionar todas as consultas de uma pasta ou apenas algumas

A configuração fica em:

`megazord/config/selecao.yaml`

### Opção A — executar todos os arquivos de uma pasta

Use:

~~~yaml
execucao:
  consultas:
    modo: "todas_da_pasta"
    pasta: "config/consultas"
    incluir_subpastas: false
    arquivos_selecionados: []
    arquivo_unico: "config/consultas.yaml"
~~~

O mecanismo deve ler todos os arquivos `.yaml` e `.yml` da pasta indicada, em ordem alfabética. Com `incluir_subpastas: true`, também procura em subpastas.

Isso permite que uma equipe mantenha grupos temáticos separados, por exemplo:

- `config/consultas/01_tar_e_aprendizagem.yaml`
- `config/consultas/02_redes_sociotecnicas.yaml`
- `config/consultas/03_letramento_de_dados.yaml`
- `config/consultas/04_letramento_em_ia.yaml`
- `config/consultas/05_mediacao_tecnologica.yaml`

Para acrescentar novas consultas, crie outro arquivo YAML no diretório e mantenha a estrutura `consultas:` com identificadores únicos.

### Opção B — executar apenas arquivos escolhidos

Altere para:

~~~yaml
execucao:
  consultas:
    modo: "arquivos_selecionados"
    pasta: "config/consultas"
    incluir_subpastas: false
    arquivos_selecionados:
      - "01_tar_e_aprendizagem.yaml"
      - "03_letramento_de_dados.yaml"
    arquivo_unico: "config/consultas.yaml"
~~~

Os nomes precisam corresponder aos arquivos existentes na pasta. Se o arquivo selecionado não existir, a validação deve interromper a execução e informar o caminho ausente.

### Opção C — usar um arquivo único

~~~yaml
execucao:
  consultas:
    modo: "arquivo_unico"
    arquivo_unico: "config/consultas.yaml"
~~~

### Dica de organização

Use uma subpasta por tema, projeto ou equipe. O sinalizador `incluir_subpastas` permite que o Megazord percorra também os diretórios internos quando o modo for `todas_da_pasta`.

Não misture consultas de projetos diferentes na mesma pasta quando elas tiverem critérios de elegibilidade ou protocolos distintos. Prefira uma pasta por protocolo.

## 5. Escolher quais fontes/repositórios bibliográficos utilizar

A seleção também fica em `config/selecao.yaml`:

~~~yaml
execucao:
  fontes:
    modo: "selecionadas"
    selecionadas:
      - "openalex"
      - "eric"
~~~

As fontes com busca direta por API habilitada nesta versão são:

| Identificador | Fonte | Uso |
|---|---|---|
| `openalex` | OpenAlex | Busca textual de trabalhos acadêmicos |
| `eric` | ERIC | Busca especializada em Educação |

Para selecionar todas as fontes que estiverem habilitadas em `config/fontes.yaml`, use:

~~~yaml
fontes:
  modo: "todas_habilitadas"
  selecionadas: []
~~~

**Atenção:** marcar uma fonte como selecionada não cria uma integração automática. Nesta versão, Scopus, Web of Science, SciELO, BDTD, RCAAP e Catálogo CAPES ainda entram por exportação RIS/CSV. Esses nomes são reconhecidos como origem de importação, não como conectores de busca direta homologados.

O Crossref é utilizado para enriquecimento pontual de metadados por DOI; não deve ser confundido com uma base de busca principal do protocolo.

## 6. Escolher a pasta e as fontes pela linha de comando

A seleção pode ser sobrescrita por parâmetros da execução, sem alterar o arquivo YAML.

Exemplo conceitual para a versão que implementa os sinalizadores:

~~~bash
megazord buscar   --selecao config/selecao.yaml   --pasta-consultas config/consultas   --todas-consultas-da-pasta   --fontes openalex,eric   --limite 20
~~~

Para selecionar arquivos específicos:

~~~bash
megazord buscar   --selecao config/selecao.yaml   --pasta-consultas config/consultas   --arquivos-consulta 01_tar_e_aprendizagem.yaml,04_letramento_em_ia.yaml   --fontes eric   --limite 20
~~~

Os parâmetros de linha de comando devem ter precedência sobre o YAML apenas para aquela execução. O diário precisa registrar os parâmetros efetivos para permitir reprodução.

## 7. Executar no Databricks

Ordem recomendada:

1. Abra `notebooks/databricks/01_validar_configuracao.py`.
2. Verifique se os YAMLs existem e se os identificadores são únicos.
3. Confira `config/selecao.yaml`: pasta, modo de consulta, arquivos escolhidos e fontes.
4. Execute `notebooks/databricks/02_busca_piloto.py` com limite baixo.
5. Inspecione erros, totais, parâmetros enviados e amostra dos metadados.
6. Só depois configure o Volume Unity Catalog e a persistência Delta.
7. Após validar o fluxo manual, configure um Lakeflow Job.

Não crie catálogo, esquema, volume, tabela ou Job em ambiente compartilhado sem verificar as permissões e convenções da organização.

## 8. Usar o Genie Code para alterar a seleção

O Genie Code pode ajudar a editar os arquivos de configuração e executar os notebooks, desde que tenha acesso ao Git Folder e ao workspace.

Solicitações de exemplo:

**Executar todos os arquivos de uma pasta**

> Configure o Megazord para executar todos os arquivos YAML de `megazord/config/consultas`, incluindo subpastas, e utilizar somente OpenAlex e ERIC. Antes de executar a busca, valide a configuração, mostre a lista de arquivos e fontes que serão usados e aguarde minha autorização para iniciar o piloto.

**Escolher consultas específicas**

> Configure o Megazord para executar somente `01_tar_e_aprendizagem.yaml` e `04_letramento_em_ia.yaml`, na pasta `megazord/config/consultas`. Utilize apenas ERIC. Não altere as expressões de busca. Valide e apresente o plano antes de executar.

**Selecionar outras bases por importação**

> Prepare a importação dos arquivos RIS exportados da Scopus e Web of Science. Identifique a origem de cada arquivo, preserve os originais e integre os registros ao modelo bibliográfico. Não tente acessar essas plataformas por raspagem nem contornar autenticação.

**Criar um novo grupo temático**

> Crie um novo arquivo YAML na pasta `megazord/config/consultas` para o eixo [NOME DO EIXO], contendo consultas independentes em português e inglês, identificadores únicos e campos compatíveis com os conectores disponíveis. Não altere as consultas existentes. Informe as strings propostas antes de incorporá-las ao protocolo.

## 9. Prompt completo para o Genie Code

Copie o prompt abaixo quando quiser que o Genie Code configure o projeto em um workspace Databricks:

~~~text
Atue como engenheiro de dados e responsável técnico pela implantação do Megazord de revisão bibliográfica.

Repositório:
https://github.com/vkschmitz/rsl-redes-sociotecnicas-aprendizagem

Objetivo:
Configurar e executar, de forma controlada e reproduzível, o motor de pesquisa bibliográfica do projeto no Databricks.

Regras obrigatórias:
1. Leia primeiro megazord/README.md e megazord/docs/guia_databricks_genie_code.md.
2. Mantenha toda a documentação e os comentários novos em português.
3. Preserve a descrição atual do repositório: "Revisão Sistemática de Literatura, utilizando bibliotecas Pandas e o scikit-learn, ambas de código aberto."
4. Não substitua, traduza ou reescreva a descrição About do GitHub.
5. Não altere as strings de pesquisa sem apresentar a proposta e obter autorização.
6. Não execute a busca definitiva sem autorização explícita.
7. Não grave chaves, tokens ou credenciais no Git.
8. Não faça raspagem não autorizada, não contorne login, CAPTCHA, paywall ou limites de API.
9. Não crie nem altere recursos compartilhados de produção sem aprovação.
10. Não invente contagens, resultados ou metadados.

Configuração desejada:
- Pasta de consultas: megazord/config/consultas
- Modo: todas_da_pasta
- Incluir subpastas: false (alterar somente se eu solicitar)
- Fontes de busca direta: openalex, eric
- Limite inicial: 20 registros por combinação consulta/fonte
- Idiomas das consultas: português e inglês

Antes de executar:
A. Inspecione a branch e os arquivos existentes.
B. Verifique os caminhos e a configuração de seleção.
C. Liste todos os arquivos de consulta que serão lidos.
D. Liste todas as fontes que serão acionadas e classifique cada uma como API direta ou importação manual.
E. Valide permissões, dependências e conectividade externa.
F. Mostre o plano de execução, sem disparar chamadas de busca.

Depois da minha autorização:
G. Execute apenas a busca-piloto.
H. Salve resultados brutos, normalizados, candidatos a duplicidade, diário e erros em local controlado.
I. Preserve proveniência de cada registro e a consulta efetivamente enviada ao provedor.
J. Não elimine automaticamente duplicidades aproximadas.
K. Apresente totais por consulta e fonte, limitações e falhas.

Seleção manual:
Se eu indicar arquivos específicos, altere somente arquivos_selecionados e modo para arquivos_selecionados.
Se eu indicar outra pasta, altere somente o caminho da pasta.
Se eu indicar outras fontes, verifique primeiro se possuem conector direto homologado. Fontes sem conector direto devem ser recebidas por RIS/CSV.

Finalize apresentando:
- configuração efetiva;
- arquivos lidos;
- fontes utilizadas;
- etapas executadas;
- arquivos/tabelas gerados;
- erros e limitações;
- confirmação de que nenhuma decisão de inclusão ou exclusão foi tomada automaticamente.
~~~

## 10. Boas práticas para outras equipes

- Cada equipe deve ter seu próprio protocolo e pasta de consultas.
- O arquivo de seleção deve explicitar quais fontes e quais arquivos estão ativos.
- O limite de resultados por consulta deve ser baixo na etapa de teste e aumentado somente após validação.
- Toda execução deve gerar um identificador, uma data, uma versão de configuração e um registro das fontes consultadas.
- Exportações originais devem ser preservadas; não sobrescrever arquivos de entrada.
- Registros bibliográficos e PDFs devem permanecer em armazenamento controlado, não no repositório público.
- A seleção de estudos deve continuar sendo uma decisão metodológica humana.

## 11. Checklist de implantação

- [ ] Git Folder conectado à branch correta.
- [ ] Dependências instaladas.
- [ ] Arquivos de configuração localizados.
- [ ] Modo de seleção de consultas confirmado.
- [ ] Lista de fontes confirmada.
- [ ] APIs e conectividade validadas.
- [ ] Busca-piloto autorizada e executada.
- [ ] Diário de busca preservado.
- [ ] Exportações e proveniência conferidas.
- [ ] Persistência Unity Catalog configurada somente após aprovação.
- [ ] Job agendado somente após validação do piloto.
