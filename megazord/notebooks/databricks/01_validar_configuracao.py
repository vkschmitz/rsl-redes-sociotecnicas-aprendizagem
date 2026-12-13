# Databricks notebook source
# MAGIC %md
# MAGIC # Megazord — 01. Validar configuração
# MAGIC
# MAGIC Valida os arquivos de consulta, os conectores habilitados e a seleção de fontes.
# MAGIC Não executa buscas, não cria tabelas e não altera recursos do Workspace.

# COMMAND ----------

from pathlib import Path
import sys

# Ajuste este caminho caso o notebook esteja fora da pasta Git Folder do Megazord.
RAIZ = Path.cwd()
for candidato in [RAIZ, *RAIZ.parents]:
    if (candidato / "config" / "selecao.yaml").exists():
        RAIZ = candidato
        break
else:
    raise FileNotFoundError(
        "Não localizei config/selecao.yaml. Ajuste RAIZ para a pasta megazord do Git Folder."
    )

PACOTE = RAIZ / "src"
if str(PACOTE) not in sys.path:
    sys.path.insert(0, str(PACOTE))

from megazord.execucao import (
    carregar_consultas,
    selecionar_fontes,
    validar_configuracoes,
)

ARQUIVO_SELECAO = str(RAIZ / "config" / "selecao.yaml")
ARQUIVO_FONTES = str(RAIZ / "config" / "fontes.yaml")
ARQUIVO_IMPLANTACAO = str(RAIZ / "config" / "implantacao_databricks.yaml")

# COMMAND ----------

consultas, arquivos_consulta = carregar_consultas(
    caminho_selecao=ARQUIVO_SELECAO
)

fontes_selecionadas = selecionar_fontes(
    caminho_fontes=ARQUIVO_FONTES,
    caminho_selecao=ARQUIVO_SELECAO,
    caminho_implantacao=ARQUIVO_IMPLANTACAO,
)

problemas = validar_configuracoes(
    caminho_fontes=ARQUIVO_FONTES,
    caminho_selecao=ARQUIVO_SELECAO,
    caminho_implantacao=ARQUIVO_IMPLANTACAO,
)

print("ARQUIVOS DE CONSULTA:")
for arquivo in arquivos_consulta:
    print(f" - {arquivo}")

print(f"Consultas configuradas: {len(consultas)}")
print(f"Fontes de busca direta selecionadas: {', '.join(fontes_selecionadas)}")

if problemas:
    print("PROBLEMAS DE CONFIGURAÇÃO:")
    for problema in problemas:
        print(f" - {problema}")
    raise ValueError("Corrija os problemas antes de executar a busca-piloto.")

print("Configuração validada. Nenhuma busca foi executada.")
