"""Consulta pontual ao Crossref para conferência de DOI."""
from __future__ import annotations
from typing import Any
from .base import requisicao_json
from ..modelos import normalizar_doi

def consultar_doi(doi: str) -> dict[str, Any]:
    doi_normalizado = normalizar_doi(doi)
    if not doi_normalizado:
        raise ValueError("Informe um DOI válido.")
    dados = requisicao_json(f"https://api.crossref.org/works/{doi_normalizado}")
    return dados.get("message", {})
