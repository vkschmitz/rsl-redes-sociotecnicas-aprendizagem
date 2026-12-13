# Databricks notebook source
# MAGIC %md
# MAGIC # RSL Research Toolkit — 03. Persistir resultados em Delta
# MAGIC
# MAGIC Modelo bloqueado até catálogo, esquema, arquivo de origem e permissões serem definidos.

# COMMAND ----------

CATALOGO = None
ESQUEMA = None
CAMINHO_CSV_NORMALIZADO = None

if not all([CATALOGO, ESQUEMA, CAMINHO_CSV_NORMALIZADO]):
    raise RuntimeError(
        "Configure catálogo, esquema e caminho dos dados antes de executar a persistência."
    )

# Após configurar e validar o ambiente:
# quadro = spark.read.option("header", True).option("inferSchema", True).csv(CAMINHO_CSV_NORMALIZADO)
# quadro.write.format("delta").mode("append").saveAsTable(f"{CATALOGO}.{ESQUEMA}.registros_normalizados")
