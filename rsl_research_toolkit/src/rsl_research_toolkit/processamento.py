"""Normalização, deduplicação e exportação."""
from __future__ import annotations
import json
import uuid
from collections import defaultdict
from pathlib import Path
from typing import Any
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .modelos import CAMPOS, normalizar_doi, normalizar_titulo

def preparar_registros(registros: list[dict[str, Any]]) -> pd.DataFrame:
    quadro = pd.DataFrame(registros)
    for campo in CAMPOS:
        if campo not in quadro.columns:
            quadro[campo] = ""
    quadro["doi_normalizado"] = quadro["doi"].map(normalizar_doi)
    quadro["titulo_normalizado"] = quadro["titulo"].map(normalizar_titulo)
    faltantes = quadro["id_registro"].fillna("").astype(str).str.len() == 0
    quadro.loc[faltantes, "id_registro"] = [str(uuid.uuid4()) for _ in range(int(faltantes.sum()))]
    return quadro

def identificar_duplicidades(quadro: pd.DataFrame, limiar_similaridade: float = 0.94):
    registros = quadro.copy()
    registros["grupo_duplicidade"] = ""
    pares: list[dict[str, Any]] = []
    por_doi: dict[str, list[int]] = defaultdict(list)
    for indice, doi in registros["doi_normalizado"].items():
        if doi:
            por_doi[doi].append(indice)
    contador = 0
    for indices in por_doi.values():
        if len(indices) > 1:
            contador += 1
            grupo = f"DOI-{contador:05d}"
            registros.loc[indices, "grupo_duplicidade"] = grupo
            for p in range(len(indices) - 1):
                for q in range(p + 1, len(indices)):
                    pares.append({"id_a": registros.loc[indices[p], "id_registro"],
                                  "id_b": registros.loc[indices[q], "id_registro"],
                                  "similaridade": 1.0, "regra": "doi_exato", "grupo": grupo})
    titulos = registros["titulo_normalizado"].fillna("").astype(str).tolist()
    validos = [i for i, titulo in enumerate(titulos) if len(titulo) >= 12]
    if len(validos) >= 2:
        matriz = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=1).fit_transform([titulos[i] for i in validos])
        similares = cosine_similarity(matriz, dense_output=False).tocoo()
        for i, j, valor in zip(similares.row, similares.col, similares.data):
            if i >= j or valor < limiar_similaridade:
                continue
            a, b = validos[i], validos[j]
            doi_a, doi_b = registros.loc[a, "doi_normalizado"], registros.loc[b, "doi_normalizado"]
            if doi_a and doi_b and doi_a == doi_b:
                continue
            pares.append({"id_a": registros.loc[a, "id_registro"], "id_b": registros.loc[b, "id_registro"],
                          "similaridade": round(float(valor), 4), "regra": "similaridade_titulo_candidato", "grupo": ""})
    return registros, pd.DataFrame(pares, columns=["id_a", "id_b", "similaridade", "regra", "grupo"])

def exportar_ris(quadro: pd.DataFrame, caminho: str | Path) -> None:
    linhas = []
    for _, item in quadro.iterrows():
        linhas.append(f"TY  - {str(item.get('tipo_documento') or 'JOUR')[:6]}")
        if item.get("titulo"):
            linhas.append(f"TI  - {item['titulo']}")
        if item.get("autores"):
            for autor in str(item["autores"]).split(";"):
                if autor.strip():
                    linhas.append(f"AU  - {autor.strip()}")
        for campo, etiqueta in (("ano", "PY"), ("doi", "DO"), ("periodico", "JO"), ("resumo", "AB"), ("url", "UR")):
            if item.get(campo):
                linhas.append(f"{etiqueta}  - {item[campo]}")
        linhas.extend(["ER  - ", ""])
    Path(caminho).write_text("\n".join(linhas), encoding="utf-8")

def salvar_execucao(pasta: str | Path, registros: list[dict[str, Any]], diarios: list[dict[str, Any]], erros=None):
    destino = Path(pasta)
    destino.mkdir(parents=True, exist_ok=True)
    with (destino / "resultados_brutos.jsonl").open("w", encoding="utf-8") as arquivo:
        for registro in registros:
            arquivo.write(json.dumps(registro.get("metadados_originais", {}), ensure_ascii=False, default=str) + "\n")
    quadro = preparar_registros(registros)
    normalizados, pares = identificar_duplicidades(quadro)
    normalizados.to_csv(destino / "registros_normalizados.csv", index=False, encoding="utf-8-sig")
    pares.to_csv(destino / "candidatos_duplicidade.csv", index=False, encoding="utf-8-sig")
    exportar_ris(normalizados, destino / "referencias.ris")
    pd.DataFrame(diarios).to_csv(destino / "diario_de_busca.csv", index=False, encoding="utf-8-sig")
    pd.DataFrame(erros or []).to_csv(destino / "erros.csv", index=False, encoding="utf-8-sig")
    resumo = {
        "total_recuperado": len(registros), "total_normalizado": len(normalizados),
        "pares_candidatos_duplicidade": len(pares), "execucoes_fonte": diarios, "erros": erros or [],
        "observacao": "Candidatos a duplicidade exigem conferência humana; os registros não são excluídos automaticamente."
    }
    (destino / "resumo_execucao.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    return resumo
