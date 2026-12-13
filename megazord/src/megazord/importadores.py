"""Importadores de arquivos RIS e CSV."""
from __future__ import annotations
import re
from pathlib import Path
from typing import Any
import pandas as pd
from .modelos import registro_base

def importar_ris(caminho: str | Path, fonte: str) -> list[dict[str, Any]]:
    texto = Path(caminho).read_text(encoding="utf-8-sig", errors="replace")
    blocos = re.split(r"(?m)^ER\s*-{0,2}\s*$", texto)
    registros = []
    for bloco in blocos:
        campos: dict[str, list[str]] = {}
        for linha in bloco.splitlines():
            correspondencia = re.match(r"^([A-Z0-9]{2})\s*-\s*(.*)$", linha.strip())
            if correspondencia:
                chave, valor = correspondencia.groups()
                campos.setdefault(chave, []).append(valor.strip())
        if not campos:
            continue
        autores = campos.get("AU", []) + campos.get("A1", []) + campos.get("A2", [])
        ano = (campos.get("PY") or campos.get("Y1") or [""])[0][:4]
        doi = (campos.get("DO") or campos.get("M3") or [""])[0]
        registros.append(registro_base(
            doi=doi, titulo=(campos.get("TI") or campos.get("T1") or [""])[0],
            autores="; ".join(autores), ano=ano, resumo=(campos.get("AB") or [""])[0],
            palavras_chave="; ".join(campos.get("KW", [])),
            periodico=(campos.get("JO") or campos.get("JF") or campos.get("T2") or [""])[0],
            tipo_documento=(campos.get("TY") or [""])[0], url=(campos.get("UR") or [""])[0],
            fonte=fonte, id_na_fonte=(campos.get("AN") or [""])[0], metadados_originais=campos,
        ))
    return registros

MAPA_CSV = {
    "doi": ["doi", "digital object identifier"],
    "titulo": ["title", "titulo", "título", "article title"],
    "autores": ["author", "authors", "autor", "autores"],
    "ano": ["year", "publication year", "ano", "data"],
    "resumo": ["abstract", "resumo", "description"],
    "palavras_chave": ["keywords", "author keywords", "palavras-chave", "assuntos"],
    "periodico": ["source title", "journal", "periodico", "periódico", "publication title"],
    "tipo_documento": ["document type", "type", "tipo de documento"],
    "idioma": ["language", "idioma"],
    "editora": ["publisher", "editora"],
    "url": ["url", "link", "document url"],
}

def importar_csv(caminho: str | Path, fonte: str) -> list[dict[str, Any]]:
    quadro = pd.read_csv(caminho, dtype=str, keep_default_na=False)
    colunas = {str(col).strip().lower(): col for col in quadro.columns}
    registros = []
    for _, linha in quadro.iterrows():
        valores: dict[str, Any] = {}
        for campo, alternativas in MAPA_CSV.items():
            for alternativa in alternativas:
                if alternativa in colunas:
                    valores[campo] = linha[colunas[alternativa]]
                    break
        valores["fonte"] = fonte
        valores["metadados_originais"] = linha.to_dict()
        registros.append(registro_base(**valores))
    return registros
