"""Utilitários comuns para conectores HTTP."""
from __future__ import annotations
import time
from typing import Any
import requests

class ErroFonte(RuntimeError):
    """Erro explícito de consulta a uma fonte bibliográfica."""

def requisicao_json(
    url: str,
    parametros: dict[str, Any] | None = None,
    cabecalhos: dict[str, str] | None = None,
    timeout: int = 30,
    tentativas: int = 3,
    intervalo: float = 0.5,
) -> dict[str, Any]:
    ultima_excecao: Exception | None = None
    for tentativa in range(tentativas):
        try:
            resposta = requests.get(
                url, params=parametros or {}, headers=cabecalhos or {}, timeout=timeout
            )
            if resposta.status_code == 429 or resposta.status_code >= 500:
                if tentativa < tentativas - 1:
                    time.sleep(intervalo * (2 ** tentativa))
                    continue
            resposta.raise_for_status()
            return resposta.json()
        except (requests.RequestException, ValueError) as exc:
            ultima_excecao = exc
            if tentativa < tentativas - 1:
                time.sleep(intervalo * (2 ** tentativa))
    raise ErroFonte(f"Falha ao consultar {url}: {ultima_excecao}") from ultima_excecao
