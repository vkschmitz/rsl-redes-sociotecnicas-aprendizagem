"""Conector da API ERIC."""
from __future__ import annotations
from datetime import datetime, timezone
from typing import Any
import time
from .base import requisicao_json
from ..modelos import registro_base

def _obter_total(dados: dict[str, Any]) -> int | None:
    for valor in (dados.get("response", {}).get("numFound"), dados.get("numFound"), dados.get("total")):
        try:
            if valor is not None:
                return int(valor)
        except (TypeError, ValueError):
            pass
    return None

def buscar(consulta_id: str, consulta: str, limite: int = 100, linhas_por_pagina: int = 100, intervalo: float = 0.5):
    url = "https://api.ies.ed.gov/eric/"
    resultados: list[dict[str, Any]] = []
    inicio = 0
    total_fonte = None
    while len(resultados) < limite:
        quantidade = min(linhas_por_pagina, limite - len(resultados))
        dados = requisicao_json(url, parametros={
            "search": consulta, "start": inicio, "rows": quantidade, "format": "json"
        })
        if total_fonte is None:
            total_fonte = _obter_total(dados)
        itens = dados.get("response", {}).get("docs")
        if itens is None:
            itens = dados.get("docs", [])
        if not itens:
            break
        for item in itens:
            autores = item.get("author", [])
            if isinstance(autores, str):
                autores = [autores]
            descritores = item.get("descriptor", [])
            if isinstance(descritores, str):
                descritores = [descritores]
            resultados.append(registro_base(
                doi=item.get("doi") or "",
                titulo=item.get("title") or "",
                autores="; ".join(autores),
                ano=item.get("publicationdateyear") or item.get("publicationyear") or "",
                resumo=item.get("description") or "",
                palavras_chave="; ".join(descritores),
                periodico=item.get("source") or "",
                tipo_documento=item.get("publicationtype") or "",
                idioma=item.get("language") or "",
                url=item.get("url") or item.get("id") or "",
                fonte="ERIC",
                id_na_fonte=item.get("id") or "",
                consulta_id=consulta_id,
                data_recuperacao=datetime.now(timezone.utc).isoformat(),
                metadados_originais=item,
            ))
        inicio += len(itens)
        if len(itens) < quantidade:
            break
        if intervalo:
            time.sleep(intervalo)
    return resultados, {
        "fonte": "ERIC", "consulta_id": consulta_id, "consulta_api": consulta,
        "total_informado_pela_fonte": total_fonte, "total_recuperado": len(resultados),
        "status": "sucesso",
    }
