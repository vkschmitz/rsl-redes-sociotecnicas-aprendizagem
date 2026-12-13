"""Interface de linha de comando do Megazord."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .execucao import executar_buscas, validar_configuracoes
from .importadores import importar_csv, importar_ris
from .processamento import salvar_execucao


def _lista_csv(valor: str | None) -> list[str] | None:
    if valor is None:
        return None
    return [item.strip() for item in valor.split(",") if item.strip()]


def criar_parser():
    parser = argparse.ArgumentParser(
        prog="megazord",
        description="Automação rastreável da revisão bibliográfica."
    )
    sub = parser.add_subparsers(dest="comando", required=True)

    validar = sub.add_parser("validar", help="Valida consultas, fontes e seleção.")
    validar.add_argument("--consultas", default=None, help="Arquivo único de consultas, quando aplicável.")
    validar.add_argument("--fontes-config", default="config/fontes.yaml")
    validar.add_argument("--selecao", default="config/selecao.yaml")
    validar.add_argument("--implantacao-config", default="config/implantacao_databricks.yaml")
    validar.add_argument("--pasta-consultas", default=None)
    validar.add_argument("--todos-consultas-da-pasta", action="store_true")
    validar.add_argument("--arquivos-consulta", default=None, help="Lista separada por vírgulas.")
    validar.add_argument("--fontes", default=None, help="Fontes de busca direta, separadas por vírgulas.")
    validar.add_argument("--todas-fontes-habilitadas", "--todas-fontes-automaticas", action="store_true")
    validar.add_argument("--incluir-subpastas", action="store_true", default=None)

    buscar = sub.add_parser("buscar", help="Executa buscas nas fontes selecionadas.")
    buscar.add_argument("--consultas", default=None, help="Arquivo único de consultas, quando aplicável.")
    buscar.add_argument("--fontes-config", default="config/fontes.yaml")
    buscar.add_argument("--selecao", default="config/selecao.yaml")
    buscar.add_argument("--implantacao-config", default="config/implantacao_databricks.yaml")
    buscar.add_argument("--pasta-consultas", default=None)
    buscar.add_argument("--todos-consultas-da-pasta", action="store_true")
    buscar.add_argument("--arquivos-consulta", default=None, help="Lista separada por vírgulas.")
    buscar.add_argument("--fontes", default=None, help="Fontes de busca direta, separadas por vírgulas.")
    buscar.add_argument("--todas-fontes-habilitadas", "--todas-fontes-automaticas", action="store_true")
    buscar.add_argument("--incluir-subpastas", action="store_true", default=None)
    buscar.add_argument("--saida", default="dados/execucoes")
    buscar.add_argument("--limite", type=int, default=None, help="Substitui o limite definido em selecao.yaml.")
    buscar.add_argument("--email-openalex", default=None)

    for nome in ("importar-ris", "importar-csv"):
        comando = sub.add_parser(nome, help="Importa uma exportação bibliográfica.")
        comando.add_argument("--arquivo", required=True)
        comando.add_argument("--fonte", required=True)
        comando.add_argument("--saida", default="dados/importados")
    return parser


def _parametros_selecao(args):
    modo = None
    arquivos = _lista_csv(args.arquivos_consulta)
    if args.todos_consultas_da_pasta:
        modo = "todas_da_pasta"
        arquivos = None
    elif arquivos:
        modo = "arquivos_selecionados"
    return {
        "caminho_consultas": args.consultas,
        "caminho_fontes": args.fontes_config,
        "caminho_selecao": args.selecao,
        "caminho_implantacao": args.implantacao_config,
        "pasta_consultas": args.pasta_consultas,
        "modo_consultas": modo,
        "arquivos_consulta": arquivos,
        "incluir_subpastas": True if args.incluir_subpastas else None,
        "fontes_selecionadas": _lista_csv(args.fontes),
        "todas_fontes_habilitadas": args.todas_fontes_habilitadas,
    }


def main():
    parser = criar_parser()
    args = parser.parse_args()

    if args.comando == "validar":
        opcoes = _parametros_selecao(args)
        problemas = validar_configuracoes(
            caminho_consultas=opcoes["caminho_consultas"],
            caminho_fontes=opcoes["caminho_fontes"],
            caminho_selecao=opcoes["caminho_selecao"],
            pasta_consultas=opcoes["pasta_consultas"],
            modo_consultas=opcoes["modo_consultas"],
            arquivos_consulta=opcoes["arquivos_consulta"],
            incluir_subpastas=opcoes["incluir_subpastas"],
            fontes_selecionadas=opcoes["fontes_selecionadas"],
            todas_fontes_habilitadas=opcoes["todas_fontes_habilitadas"],
            caminho_implantacao=opcoes["caminho_implantacao"],
        )
        if problemas:
            print("\n".join(f"- {item}" for item in problemas))
            raise SystemExit(1)
        print("Configurações válidas.")
        return

    if args.comando == "buscar":
        if args.limite is not None and args.limite <= 0:
            parser.error("--limite deve ser maior que zero.")
        opcoes = _parametros_selecao(args)
        resumo = executar_buscas(
            caminho_consultas=opcoes["caminho_consultas"],
            caminho_fontes=opcoes["caminho_fontes"],
            pasta_saida=args.saida,
            limite=args.limite,
            email_openalex=args.email_openalex,
            caminho_selecao=opcoes["caminho_selecao"],
            pasta_consultas=opcoes["pasta_consultas"],
            modo_consultas=opcoes["modo_consultas"],
            arquivos_consulta=opcoes["arquivos_consulta"],
            incluir_subpastas=opcoes["incluir_subpastas"],
            fontes_selecionadas=opcoes["fontes_selecionadas"],
            todas_fontes_habilitadas=opcoes["todas_fontes_habilitadas"],
            caminho_implantacao=opcoes["caminho_implantacao"],
        )
        print(json.dumps(resumo, ensure_ascii=False, indent=2, default=str))
        return

    if args.comando in ("importar-ris", "importar-csv"):
        registros = (
            importar_ris(args.arquivo, args.fonte)
            if args.comando == "importar-ris"
            else importar_csv(args.arquivo, args.fonte)
        )
        resumo = salvar_execucao(
            Path(args.saida) / Path(args.arquivo).stem, registros, [], []
        )
        print(json.dumps(resumo, ensure_ascii=False, indent=2, default=str))


if __name__ == "__main__":
    main()
