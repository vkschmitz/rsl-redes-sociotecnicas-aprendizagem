"""Orquestração de consultas e seleção de fontes bibliográficas."""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from .conectores import eric, openalex
from .processamento import salvar_execucao

CONECTORES_API = {
    "openalex": openalex,
    "eric": eric,
}


def carregar_yaml(caminho: str | Path) -> dict[str, Any]:
    arquivo = Path(caminho)
    if not arquivo.exists():
        raise FileNotFoundError(f"Arquivo de configuração não encontrado: {arquivo}")
    with arquivo.open("r", encoding="utf-8") as entrada:
        dados = yaml.safe_load(entrada) or {}
    if not isinstance(dados, dict):
        raise ValueError(f"Configuração YAML inválida: {arquivo}")
    return dados


def _carregar_selecao(caminho_selecao: str | None) -> dict[str, Any]:
    if not caminho_selecao:
        return {}
    return carregar_yaml(caminho_selecao).get("execucao", {})


def carregar_consultas(
    caminho_selecao: str | None = "config/selecao.yaml",
    caminho_consultas: str | None = None,
    pasta_consultas: str | None = None,
    modo_consultas: str | None = None,
    arquivos_consulta: list[str] | None = None,
    incluir_subpastas: bool | None = None,
) -> tuple[list[dict[str, Any]], list[str]]:
    """Carrega um arquivo único, arquivos selecionados ou todos os YAML de uma pasta."""
    selecao = _carregar_selecao(caminho_selecao)
    cfg = selecao.get("consultas", {})

    modo = modo_consultas or cfg.get("modo", "arquivo_unico")
    pasta = Path(pasta_consultas or cfg.get("pasta", "config/consultas"))
    incluir = cfg.get("incluir_subpastas", False) if incluir_subpastas is None else incluir_subpastas
    selecionados = arquivos_consulta if arquivos_consulta is not None else cfg.get("arquivos_selecionados", [])

    if modo == "todas_da_pasta":
        if not pasta.exists() or not pasta.is_dir():
            raise FileNotFoundError(f"Pasta de consultas não encontrada: {pasta}")
        padrao = "**/*.y*ml" if incluir else "*.y*ml"
        arquivos = sorted(pasta.glob(padrao))
        if not arquivos:
            raise ValueError(f"Nenhum arquivo YAML encontrado na pasta: {pasta}")
    elif modo == "arquivos_selecionados":
        if not selecionados:
            raise ValueError("Modo arquivos_selecionados exige ao menos um arquivo em arquivos_selecionados.")
        arquivos = []
        for nome in selecionados:
            candidato = pasta / nome
            if not candidato.is_file():
                raise FileNotFoundError(f"Arquivo selecionado não encontrado: {candidato}")
            arquivos.append(candidato)
    elif modo == "arquivo_unico":
        unico = caminho_consultas or cfg.get("arquivo_unico", "config/consultas.yaml")
        candidato = Path(unico)
        if not candidato.is_file():
            raise FileNotFoundError(f"Arquivo único de consultas não encontrado: {candidato}")
        arquivos = [candidato]
    else:
        raise ValueError(
            "Modo de consultas inválido. Use todas_da_pasta, arquivos_selecionados ou arquivo_unico."
        )

    consultas: list[dict[str, Any]] = []
    ids: set[str] = set()
    arquivos_lidos: list[str] = []
    for arquivo in arquivos:
        dados = carregar_yaml(arquivo)
        itens = dados.get("consultas", [])
        if not isinstance(itens, list):
            raise ValueError(f"O campo 'consultas' precisa ser uma lista: {arquivo}")
        for item in itens:
            if not isinstance(item, dict):
                raise ValueError(f"Consulta inválida em {arquivo}: esperado objeto YAML.")
            identificador = item.get("id")
            if not identificador:
                raise ValueError(f"Consulta sem identificador no arquivo: {arquivo}")
            if identificador in ids:
                raise ValueError(f"Identificador de consulta duplicado: {identificador}")
            ids.add(identificador)
            consulta = dict(item)
            consulta["arquivo_origem"] = str(arquivo)
            consultas.append(consulta)
        arquivos_lidos.append(str(arquivo))

    return consultas, arquivos_lidos


def selecionar_fontes(
    caminho_fontes: str,
    caminho_selecao: str | None = "config/selecao.yaml",
    fontes_sobrescritas: list[str] | None = None,
    todas_habilitadas: bool = False,
    caminho_implantacao: str | None = "config/implantacao_databricks.yaml",
) -> list[str]:
    """Retorna apenas fontes com conector de busca direta implementado.

    A configuração de implantação é a fonte de verdade para a seleção manual
    das bases. O arquivo de seleção de consultas é usado apenas como fallback
    para projetos que ainda não possuem implantação_databricks.yaml.
    """
    configuracoes = carregar_yaml(caminho_fontes).get("fontes", {})
    cfg_buscas: dict[str, Any] = {}
    if caminho_implantacao and Path(caminho_implantacao).is_file():
        cfg_buscas = carregar_yaml(caminho_implantacao).get("buscas", {})

    cfg_execucao = _carregar_selecao(caminho_selecao)
    cfg_fontes_fallback = cfg_execucao.get("fontes", {})

    if fontes_sobrescritas is not None:
        solicitadas = fontes_sobrescritas
    elif todas_habilitadas or cfg_buscas.get("usar_todas_as_fontes_automaticas_habilitadas", False):
        solicitadas = [
            nome for nome, cfg in configuracoes.items()
            if isinstance(cfg, dict) and cfg.get("habilitada", False) and nome in CONECTORES_API
        ]
    elif cfg_buscas.get("fontes_selecionadas") is not None:
        solicitadas = cfg_buscas.get("fontes_selecionadas", [])
    elif cfg_fontes_fallback.get("modo") == "todas_habilitadas":
        solicitadas = [
            nome for nome, cfg in configuracoes.items()
            if isinstance(cfg, dict) and cfg.get("habilitada", False) and nome in CONECTORES_API
        ]
    else:
        solicitadas = cfg_fontes_fallback.get("selecionadas", ["openalex", "eric"])

    fontes_invalidas = sorted(set(solicitadas) - set(CONECTORES_API))
    if fontes_invalidas:
        raise ValueError(
            "Fontes sem conector de busca direta homologado: "
            + ", ".join(fontes_invalidas)
            + ". Para essas bases, utilize importação RIS/CSV."
        )

    fontes_finais = []
    for nome in solicitadas:
        cfg = configuracoes.get(nome)
        if not cfg or not cfg.get("habilitada", False):
            raise ValueError(f"A fonte '{nome}' não está habilitada em {caminho_fontes}.")
        fontes_finais.append(nome)
    return fontes_finais


def validar_configuracoes(
    caminho_consultas: str | None = None,
    caminho_fontes: str = "config/fontes.yaml",
    caminho_selecao: str | None = "config/selecao.yaml",
    pasta_consultas: str | None = None,
    modo_consultas: str | None = None,
    arquivos_consulta: list[str] | None = None,
    incluir_subpastas: bool | None = None,
    fontes_selecionadas: list[str] | None = None,
    todas_fontes_habilitadas: bool = False,
    caminho_implantacao: str | None = "config/implantacao_databricks.yaml",
) -> list[str]:
    problemas: list[str] = []
    try:
        consultas, _ = carregar_consultas(
            caminho_selecao, caminho_consultas, pasta_consultas, modo_consultas,
            arquivos_consulta, incluir_subpastas
        )
        if not consultas:
            problemas.append("Nenhuma consulta foi carregada.")
        for item in consultas:
            if not item.get("expressao_logica"):
                problemas.append(f"Consulta sem expressão lógica: {item.get('id')}")
    except Exception as exc:
        problemas.append(str(exc))

    try:
        fontes = selecionar_fontes(
            caminho_fontes, caminho_selecao, fontes_selecionadas,
            todas_fontes_habilitadas, caminho_implantacao
        )
        if not fontes:
            problemas.append("Nenhuma fonte de busca direta foi selecionada.")
    except Exception as exc:
        problemas.append(str(exc))
    return problemas


def executar_buscas(
    caminho_consultas: str | None,
    caminho_fontes: str,
    pasta_saida: str,
    limite: int | None = None,
    email_openalex: str | None = None,
    caminho_selecao: str | None = "config/selecao.yaml",
    pasta_consultas: str | None = None,
    modo_consultas: str | None = None,
    arquivos_consulta: list[str] | None = None,
    incluir_subpastas: bool | None = None,
    fontes_selecionadas: list[str] | None = None,
    todas_fontes_habilitadas: bool = False,
    caminho_implantacao: str | None = "config/implantacao_databricks.yaml",
) -> dict[str, Any]:
    """Executa consultas e fontes escolhidas, registrando também falhas parciais."""
    cfg_execucao = _carregar_selecao(caminho_selecao)
    cfg_buscas = {}
    if caminho_implantacao and Path(caminho_implantacao).is_file():
        cfg_buscas = carregar_yaml(caminho_implantacao).get("buscas", {})
    if limite is None:
        limite = int(
            cfg_buscas.get(
                "limite_por_consulta_e_fonte",
                cfg_execucao.get("limite_por_consulta_fonte", 100),
            )
        )
    if limite <= 0:
        raise ValueError("O limite por consulta e fonte deve ser maior que zero.")

    consultas, arquivos_lidos = carregar_consultas(
        caminho_selecao, caminho_consultas, pasta_consultas, modo_consultas,
        arquivos_consulta, incluir_subpastas
    )
    fontes = selecionar_fontes(
        caminho_fontes, caminho_selecao, fontes_selecionadas,
        todas_fontes_habilitadas, caminho_implantacao
    )

    registros: list[dict[str, Any]] = []
    diarios: list[dict[str, Any]] = []
    erros: list[dict[str, Any]] = []

    for consulta in consultas:
        if not consulta.get("ativa", True):
            continue
        consulta_id = consulta["id"]

        for nome_fonte in fontes:
            termo = consulta.get(f"termos_{nome_fonte}")
            if not termo:
                diarios.append({
                    "fonte": nome_fonte,
                    "consulta_id": consulta_id,
                    "status": "ignorada",
                    "motivo": f"Não há campo termos_{nome_fonte} nesta consulta.",
                    "arquivo_origem": consulta.get("arquivo_origem", ""),
                })
                continue

            configuracao = carregar_yaml(caminho_fontes).get("fontes", {}).get(nome_fonte, {})
            try:
                conector = CONECTORES_API[nome_fonte]
                if nome_fonte == "openalex":
                    itens, diario = conector.buscar(
                        consulta_id, termo, limite, email_openalex,
                        float(configuracao.get("intervalo_minimo_segundos", 0.2))
                    )
                else:
                    itens, diario = conector.buscar(
                        consulta_id, termo, limite,
                        int(configuracao.get("limite_por_pagina", 100)),
                        float(configuracao.get("intervalo_minimo_segundos", 0.5))
                    )
                diario["expressao_logica_protocolada"] = consulta["expressao_logica"]
                diario["idioma"] = consulta.get("idioma", "")
                diario["eixo"] = consulta.get("eixo", "")
                diario["arquivo_origem"] = consulta.get("arquivo_origem", "")
                diario["data_execucao_utc"] = datetime.now(timezone.utc).isoformat()
                diarios.append(diario)
                registros.extend(itens)
            except Exception as exc:
                erros.append({
                    "fonte": nome_fonte,
                    "consulta_id": consulta_id,
                    "arquivo_origem": consulta.get("arquivo_origem", ""),
                    "erro": str(exc),
                    "data_utc": datetime.now(timezone.utc).isoformat(),
                })

    pasta = Path(pasta_saida) / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    resumo = salvar_execucao(pasta, registros, diarios, erros)
    resumo["arquivos_consulta_lidos"] = arquivos_lidos
    resumo["fontes_selecionadas"] = fontes
    resumo["limite_por_consulta_fonte"] = limite
    return resumo
