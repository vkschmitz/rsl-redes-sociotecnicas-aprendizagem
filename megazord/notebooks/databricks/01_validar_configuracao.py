# Databricks notebook source
# MAGIC %md
# MAGIC # Megazord — 01. Validar configuração
# MAGIC
# MAGIC Valida o protocolo, todos os arquivos de consulta selecionados e as fontes.
# MAGIC Não executa buscas nem cria tabelas.

# COMMAND ----------

from pathlib import Path
import sys

# Ajuste para o caminho real do Git Folder, caso Path.cwd() não aponte para a pasta megazord.
PASTA_MEGAZORD = Path.cwd()
PASTA_PACOTE = PASTA_MEGAZORD / "src"
if str(PASTA_PACOTE) not in sys.path:
    sys.path.insert(0, str(PASTA_PACOTE))

from megazord.execucao import carregar_consultas, selecionar_fontes, validar_configuracoes

CAMINHO_SELECAO = PASTA_MEGAZORD / "config" / "selecao.yaml"
CAMINHO_FONTES = PASTA_MEGAZORD / "config" / "fontes.yaml"
CAMINHO_PROTOCOLO = PASTA_MEGAZORD / "config" / "protocolo.yaml"

for caminho in (CAMINHO_SELECAO, CAMINHO_FONTES, CAMINHO_PROTOCOLO):
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")

problemas = validar_configuracoes(
    caminho_fontes=str(CAMINHO_FONTES),
    caminho_selecao=str(CAMINHO_SELECAO),
)
if problemas:
    raise ValueError("\n".join(problemas))

consultas, arquivos_lidos = carregar_consultas(
    caminho_selecao=str(CAMINHO_SELECAO)
)
fontes = selecionar_fontes(
    caminho_fontes=str(CAMINHO_FONTES),
    caminho_selecao=str(CAMINHO_SELECAO),
)

print(f"Arquivos de consulta lidos: {len(arquivos_lidos)}")
for arquivo in arquivos_lidos:
    print(f"- {arquivo}")
print(f"Consultas carregadas: {len(consultas)}")
print(f"Consultas ativas: {sum(bool(c.get('ativa', True)) for c in consultas)}")
print(f"Fontes de busca direta selecionadas: {', '.join(fontes)}")
print("Validação concluída. Nenhuma busca foi executada.")
