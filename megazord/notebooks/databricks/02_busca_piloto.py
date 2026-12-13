# Databricks notebook source
# MAGIC %md
# MAGIC # Megazord — 02. Busca-piloto
# MAGIC
# MAGIC Execute após validar os arquivos e confirmar conectividade HTTPS e destino de saída.

# COMMAND ----------

from pathlib import Path
import sys

# Ajuste para o caminho do Git Folder no Workspace.
PASTA_MEGazord = Path.cwd()
PASTA_PACOTE = PASTA_MEGazord / "src"
if str(PASTA_PACOTE) not in sys.path:
    sys.path.insert(0, str(PASTA_PACOTE))

from megazord.execucao import executar_buscas

# Limite piloto deliberadamente pequeno.
# Troque o caminho temporário por um Volume Unity Catalog autorizado para persistência.
resultado = executar_buscas(
    caminho_consultas=str(PASTA_MEGazord / "config" / "consultas.yaml"),
    caminho_fontes=str(PASTA_MEGazord / "config" / "fontes.yaml"),
    pasta_saida="/tmp/megazord_piloto",
    limite=20,
)

print(resultado)
