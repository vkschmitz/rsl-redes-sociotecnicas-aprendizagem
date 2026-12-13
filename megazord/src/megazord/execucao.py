"""Orquestração das consultas configuradas."""
from __future__ import annotations
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import yaml
from .conectores import eric, openalex
from .processamento import salvar_execucao

def carregar_yaml(caminho: str | Path) -> dict[str, Any]:
    with Path(caminho).open("r", encoding="utf-8") as arquivo:
        dados = yaml.safe_load(arquivo) or {}
    if not isinstance(dados, dict):
        raise ValueError(f"Configuração YAML inválida: {caminho}")
    return dados

def validar_configuracoes(caminho_consultas: str, caminho_fontes: str) -> list[str]:
    problemas = []
    consultas = carregar_yaml(caminho_consultas).get("consultas", [])
    fontes = carregar_yaml(caminho_fontes).get("fontes", {})
    if not consultas:
        problemas.append("Nenhuma consulta foi configurada.")
    ids = [item.get("id") for item in consultas]
    if len(ids) != len(set(ids)):
        problemas.append("Há identificadores de consulta duplicados.")
    for item in consultas:
        if not item.get("id") or not item.get("expressao_logica"):
            problemas.append("Toda consulta precisa de id e expressao_logica.")
    for fonte in ("openalex", "eric"):
        if fonte not in fontes:
            problemas.append(f"Configuração ausente para a fonte {fonte}.")
    return problemas

def executar_buscas(caminho_consultas: str, caminho_fontes: str, pasta_saida: str, limite: int = 100, email_openalex: str | None = None):
    cfg_consultas = carregar_yaml(caminho_consultas).get("consultas", [])
    cfg_fontes = carregar_yaml(caminho_fontes).get("fontes", {})
    registros, diarios, erros = [], [], []
    for consulta in cfg_consultas:
        if not consulta.get("ativa", True):
            continue
        consulta_id = consulta["id"]
        for nome_fonte, chave in (("openalex", "termos_openalex"), ("eric", "termos_eric")):
            configuracao = cfg_fontes.get(nome_fonte, {})
            termo = consulta.get(chave)
            if not configuracao.get("habilitada", False) or not termo:
                continue
            try:
                if nome_fonte == "openalex":
                    itens, diario = openalex.buscar(
                        consulta_id, termo, limite, email_openalex,
                        float(configuracao.get("intervalo_minimo_segundos", 0.2))
                    )
                else:
                    itens, diario = eric.buscar(
                        consulta_id, termo, limite,
                        int(configuracao.get("limite_por_pagina", 100)),
                        float(configuracao.get("intervalo_minimo_segundos", 0.5))
                    )
                diario["expressao_logica_protocolada"] = consulta["expressao_logica"]
                diario["idioma"] = consulta.get("idioma", "")
                diario["data_execucao_utc"] = datetime.now(timezone.utc).isoformat()
                diarios.append(diario)
                registros.extend(itens)
            except Exception as exc:
                erros.append({
                    "fonte": nome_fonte, "consulta_id": consulta_id,
                    "erro": str(exc), "data_utc": datetime.now(timezone.utc).isoformat(),
                })
    pasta = Path(pasta_saida) / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return salvar_execucao(pasta, registros, diarios, erros)
