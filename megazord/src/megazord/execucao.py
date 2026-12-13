"""Orquestração das consultas configuradas."""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from .conectores import eric, openalex
from .processamento import salvar_execucao

CONECTORES_AUTOMATICOS = {
    "openalex": openalex.buscar,
    "eric": eric.buscar,
}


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
    for fonte in CONECTORES_AUTOMATICOS:
        if fonte not in fontes:
            problemas.append(f"Configuração ausente para a fonte {fonte}.")
    return problemas


def listar_fontes(caminho_fontes: str) -> list[dict[str, Any]]:
    configuracao = carregar_yaml(caminho_fontes).get("fontes", {})
    itens = []
    for nome, dados in configuracao.items():
        if not isinstance(dados, dict):
            continue
        itens.append({
            "fonte": nome,
            "tipo": dados.get("tipo", "não informado"),
            "habilitada": bool(dados.get("habilitada", False)),
            "busca_automatica_disponivel": nome in CONECTORES_AUTOMATICOS,
            "observacao": dados.get("nota", ""),
        })
    importacao = configuracao.get("importacao_bibliografica", {})
    if importacao:
        for nome in importacao.get("fontes_previstas", []):
            itens.append({
                "fonte": nome,
                "tipo": "importação RIS/CSV",
                "habilitada": bool(importacao.get("habilitada", True)),
                "busca_automatica_disponivel": False,
                "observacao": "Pesquisar na interface oficial e importar a exportação bibliográfica.",
            })
    return itens


def executar_buscas(
    caminho_consultas: str,
    caminho_fontes: str,
    pasta_saida: str,
    limite: int = 100,
    email_openalex: str | None = None,
    fontes_selecionadas: list[str] | None = None,
):
    cfg_consultas = carregar_yaml(caminho_consultas).get("consultas", [])
    cfg_fontes = carregar_yaml(caminho_fontes).get("fontes", {})

    habilitadas = {
        nome for nome in CONECTORES_AUTOMATICOS
        if cfg_fontes.get(nome, {}).get("habilitada", False)
    }
    if fontes_selecionadas is None:
        fontes_ativas = habilitadas
    else:
        solicitadas = {nome.strip().lower() for nome in fontes_selecionadas if nome.strip()}
        desconhecidas = solicitadas - set(CONECTORES_AUTOMATICOS)
        if desconhecidas:
            raise ValueError(
                "Fontes sem conector de busca automática nesta versão: "
                + ", ".join(sorted(desconhecidas))
                + ". Para essas fontes, pesquise na interface oficial e importe RIS/CSV."
            )
        fontes_ativas = solicitadas & habilitadas

    registros, diarios, erros = [], [], []

    for consulta in cfg_consultas:
        if not consulta.get("ativa", True):
            continue
        consulta_id = consulta["id"]

        for nome_fonte in sorted(fontes_ativas):
            chave = "termos_openalex" if nome_fonte == "openalex" else "termos_eric"
            termo = consulta.get(chave)
            if not termo:
                continue
            configuracao = cfg_fontes.get(nome_fonte, {})
            try:
                if nome_fonte == "openalex":
                    itens, diario = openalex.buscar(
                        consulta_id,
                        termo,
                        limite,
                        email_openalex,
                        float(configuracao.get("intervalo_minimo_segundos", 0.2)),
                    )
                else:
                    itens, diario = eric.buscar(
                        consulta_id,
                        termo,
                        limite,
                        int(configuracao.get("limite_por_pagina", 100)),
                        float(configuracao.get("intervalo_minimo_segundos", 0.5)),
                    )
                diario["expressao_logica_protocolada"] = consulta["expressao_logica"]
                diario["idioma"] = consulta.get("idioma", "")
                diario["data_execucao_utc"] = datetime.now(timezone.utc).isoformat()
                diarios.append(diario)
                registros.extend(itens)
            except Exception as exc:
                erros.append({
                    "fonte": nome_fonte,
                    "consulta_id": consulta_id,
                    "erro": str(exc),
                    "data_utc": datetime.now(timezone.utc).isoformat(),
                })

    pasta = Path(pasta_saida) / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return salvar_execucao(pasta, registros, diarios, erros)
