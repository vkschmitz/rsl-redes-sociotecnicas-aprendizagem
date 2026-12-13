"""Modelos e normalização bibliográfica."""
from __future__ import annotations
import re
import unicodedata
from typing import Any

CAMPOS = [
    "id_registro", "doi", "titulo", "autores", "ano", "resumo",
    "palavras_chave", "periodico", "tipo_documento", "idioma",
    "editora", "url", "fonte", "id_na_fonte", "consulta_id",
    "data_recuperacao", "metadados_originais"
]

def limpar_texto(valor: Any) -> str:
    if valor is None:
        return ""
    if isinstance(valor, list):
        return "; ".join(str(x) for x in valor if x is not None)
    return re.sub(r"\s+", " ", str(valor)).strip()

def normalizar_titulo(valor: Any) -> str:
    texto = limpar_texto(valor).lower()
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    texto = re.sub(r"[^a-z0-9]+", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()

def normalizar_doi(valor: Any) -> str:
    doi = limpar_texto(valor).lower()
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi)
    doi = re.sub(r"^doi:\s*", "", doi)
    return doi.strip().rstrip(" .")

def registro_base(**valores: Any) -> dict[str, Any]:
    registro = {campo: "" for campo in CAMPOS}
    registro.update(valores)
    registro["doi"] = normalizar_doi(registro.get("doi"))
    for campo in ("titulo", "autores", "resumo", "palavras_chave"):
        registro[campo] = limpar_texto(registro.get(campo))
    return registro
