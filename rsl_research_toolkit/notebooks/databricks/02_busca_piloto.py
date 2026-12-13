# Databricks notebook source
# MAGIC %md
# MAGIC # RSL Research Toolkit — 02. Busca-piloto
# MAGIC
# MAGIC A execução utiliza a seleção configurada em config/selecao.yaml.
# MAGIC Antes de executar, confira a pasta de consultas, os arquivos incluídos,
# MAGIC as fontes e o limite por consulta/fonte.

# COMMAND ----------

from pathlib import Path
import sys

# Ajuste este caminho para a pasta do RSL Research Toolkit do Git Folder no Workspace.
PASTA_RSL_RESEARCH_TOOLKIT = Path.cwd()

# Se o notebook estiver aberto em uma subpasta, localiza a raiz do RSL Research Toolkit.
candidatos = [PASTA_RSL_RESEARCH_TOOLKIT, *PASTA_RSL_RESEARCH_TOOLKIT.parents]
for candidato in candidatos:
    if (candidato / "config" / "selecao.yaml").exists():
        PASTA_RSL_RESEARCH_TOOLKIT = candidato
        break
else:
    raise FileNotFoundError(
        "Não localizei config/selecao.yaml. Ajuste PASTA_RSL_RESEARCH_TOOLKIT para a pasta do RSL Research Toolkit do Git Folder."
    )

PASTA_PACOTE = PASTA_RSL_RESEARCH_TOOLKIT / "src"
if str(PASTA_PACOTE) not in sys.path:
    sys.path.insert(0, str(PASTA_PACOTE))

from rsl_research_toolkit.execucao import carregar_consultas, selecionar_fontes, executar_buscas

CAMINHO_SELECAO = str(PASTA_RSL_RESEARCH_TOOLKIT / "config" / "selecao.yaml")
CAMINHO_FONTES = str(PASTA_RSL_RESEARCH_TOOLKIT / "config" / "fontes.yaml")

# Mostra o plano efetivo antes da coleta.
consultas, arquivos_lidos = carregar_consultas(caminho_selecao=CAMINHO_SELECAO)
fontes_ativas = selecionar_fontes(
    caminho_fontes=CAMINHO_FONTES,
    caminho_selecao=CAMINHO_SELECAO,
)

print("Arquivos de consultas:")
for arquivo in arquivos_lidos:
    print(f" - {arquivo}")

print(f"Consultas ativas: {sum(bool(item.get('ativa', True)) for item in consultas)}")
print(f"Fontes de busca direta: {', '.join(fontes_ativas)}")

# COMMAND ----------

# Busca-piloto deliberadamente limitada.
# Altere limite somente depois de revisar o plano acima e a configuração.
# Para persistência durável, troque a pasta temporária por um Volume Unity Catalog aprovado.
resultado = executar_buscas(
    caminho_consultas=None,
    caminho_fontes=CAMINHO_FONTES,
    pasta_saida="/tmp/rsl_research_toolkit_piloto",
    limite=20,
    caminho_selecao=CAMINHO_SELECAO,
)

print(resultado)
