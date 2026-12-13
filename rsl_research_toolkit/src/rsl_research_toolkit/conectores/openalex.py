"""Conector de busca ao OpenAlex."""
from __future__ import annotations
from datetime import datetime, timezone
from typing import Any
import time
from .base import requisicao_json
from ..modelos import registro_base

def _resumo_openalex(indice: dict[str, list[int]] | None) -> str:
    if not indice:
        return ""
    palavras = []
    for palavra, posicoes in indice.items():
        for posicao in posicoes:
            palavras.append((posicao, palavra))
    palavras.sort(key=lambda item: item[0])
    return " ".join(palavra for _, palavra in palavras)

def buscar(
    consulta_id: str,
    consulta: str,
    limite: int = 100,
    email: str | None = None,
    intervalo: float = 0.2,
):
    """Pesquisa textual no endpoint de trabalhos.

    A consulta enviada ao parâmetro search é uma adaptação textual da estratégia.
    A expressão lógica integral é preservada separadamente no diário de execução.
    """
    url = "https://api.openalex.org/works"
    resultados: list[dict[str, Any]] = []
    cursor = "*"
    total_fonte = None
    while len(resultados) < limite:
        quantidade = min(100, limite - len(resultados))
        parametros = {"search": consulta, "per-page": quantidade, "cursor": cursor}
        if email:
            parametros["mailto"] = email
        dados = requisicao_json(url, parametros=parametros)
        meta = dados.get("meta", {})
        if total_fonte is None:
            total_fonte = meta.get("count")
        for item in dados.get("results", []):
            autores = []
            for autoria in item.get("authorships", []):
                nome = (autoria.get("author") or {}).get("display_name")
                if nome:
                    autores.append(nome)
            fonte = ((item.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
            resultados.append(registro_base(
                doi=item.get("doi") or "",
                titulo=item.get("title") or "",
                autores="; ".join(autores),
                ano=item.get("publication_year") or "",
                resumo=_resumo_openalex(item.get("abstract_inverted_index")),
                periodico=fonte,
                tipo_documento=item.get("type") or "",
                url=item.get("id") or item.get("doi") or "",
                fonte="OpenAlex",
                id_na_fonte=item.get("id") or "",
                consulta_id=consulta_id,
                data_recuperacao=datetime.now(timezone.utc).isoformat(),
                metadados_originais=item,
            ))
        proximo = meta.get("next_cursor")
        if not proximo or not dados.get("results"):
            break
        cursor = proximo
        if intervalo:
            time.sleep(intervalo)
    diario = {
        "fonte": "OpenAlex",
        "consulta_id": consulta_id,
        "consulta_api": consulta,
        "total_informado_pela_fonte": total_fonte,
        "total_recuperado": len(resultados),
        "status": "sucesso",
    }
    return resultados, diario
