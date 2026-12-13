# Databricks notebook source
# MAGIC %md
# MAGIC # Megazord — 02. Busca-piloto
# MAGIC
# MAGIC A execução utiliza a seleção configurada em config/selecao.yaml.
# MAGIC Antes de executar, confira a pasta de consultas, os arquivos incluídos,
# MAGIC as fontes e o limite por consulta/fonte.

# COMMAND ----------

from pathlib import Path
import sys

# Ajuste este caminho para a pasta megazord do Git Folder no Workspace.
PASTA_MEGazord = Path.cwd()

# Se o notebook estiver aberto em uma subpasta, localiza a raiz do Megazord.
candidatos = [PASTA_MEGazord, *PASTA_MEGazord.parents]
for candidato in candidatos:
    if (candidato / "config" / "selecao.yaml").exists():
        PASTA_MEGazord = candidato
        break
else:
    raise FileNotFoundError(
        "Não localizei config/selecao.yaml. Ajuste PASTA_MEGazord para a pasta megazord do Git Folder."
    )

PASTA_PACOTE = PASTA_MEGazord / "src"
if str(PASTA_PACOTE) not in sys.path:
    sys.path.insert(0, str(PASTA_PACOTE))

from megazord.execucao import carregar_consultas, selecionar_fontes, executar_buscas

CAMINHO_SELECAO = str(PASTA_MEGazord / "config" / "selecao.yaml")
CAMINHO_FONTES = str(PASTA_MEGazord / "config" / "fontes.yaml")
CAMINHO_IMPLANTACAO = str(PASTA_MEGazord / "config" / "implantacao_databricks.yaml")

# Mostra o plano efetivo antes da coleta.
consultas, arquivos_lidos = carregar_consultas(caminho_selecao=CAMINHO_SELECAO)
fontes_ativas = selecionar_fontes(
    caminho_fontes=CAMINHO_FONTES,
    caminho_selecao=CAMINHO_SELECAO,
    caminho_implantacao=CAMINHO_IMPLANTACAO,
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
    pasta_saida="/tmp/megazord_piloto",
    limite=20,
    caminho_selecao=CAMINHO_SELECAO,
    caminho_implantacao=CAMINHO_IMPLANTACAO,
)

print(resultado)
