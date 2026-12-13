# Databricks notebook source
# MAGIC %md
# MAGIC # Megazord — 01. Validar configuração
# MAGIC
# MAGIC Verifica os arquivos YAML antes de qualquer coleta. Não executa buscas nem cria tabelas.

# COMMAND ----------

from pathlib import Path
import yaml

RAIZ = Path.cwd()
CAMINHO_CONSULTAS = RAIZ / "config" / "consultas.yaml"
CAMINHO_FONTES = RAIZ / "config" / "fontes.yaml"
CAMINHO_PROTOCOLO = RAIZ / "config" / "protocolo.yaml"

for caminho in (CAMINHO_CONSULTAS, CAMINHO_FONTES, CAMINHO_PROTOCOLO):
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")

with CAMINHO_CONSULTAS.open(encoding="utf-8") as arquivo:
    cfg_consultas = yaml.safe_load(arquivo)
with CAMINHO_FONTES.open(encoding="utf-8") as arquivo:
    cfg_fontes = yaml.safe_load(arquivo)
with CAMINHO_PROTOCOLO.open(encoding="utf-8") as arquivo:
    protocolo = yaml.safe_load(arquivo)

consultas = cfg_consultas.get("consultas", [])
assert consultas, "Nenhuma consulta configurada."
assert len({c["id"] for c in consultas}) == len(consultas), "IDs de consulta duplicados."

print(f"Protocolo: {protocolo['protocolo']['id']} — versão {protocolo['protocolo']['versao']}")
print(f"Consultas ativas: {sum(bool(c.get('ativa', True)) for c in consultas)}")
print(f"Fontes configuradas: {', '.join(cfg_fontes.get('fontes', {}).keys())}")
print("Validação estrutural concluída. Nenhuma busca foi executada.")
