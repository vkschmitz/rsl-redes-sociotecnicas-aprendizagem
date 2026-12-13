"""Interface de linha de comando do Megazord."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .execucao import executar_buscas, listar_fontes, validar_configuracoes
from .importadores import importar_csv, importar_ris
from .processamento import salvar_execucao


def criar_parser():
    parser = argparse.ArgumentParser(
        prog="megazord",
        description="Automação rastreável da revisão bibliográfica.",
    )
    sub = parser.add_subparsers(dest="comando", required=True)

    validar = sub.add_parser("validar", help="Valida os arquivos de configuração.")
    validar.add_argument("--consultas", default="config/consultas.yaml")
    validar.add_argument("--fontes", default="config/fontes.yaml")

    lista = sub.add_parser("fontes", help="Lista as fontes disponíveis e sua forma de uso.")
    lista.add_argument("--config", default="config/fontes.yaml")

    buscar = sub.add_parser("buscar", help="Executa busca-piloto nas fontes automáticas habilitadas.")
    buscar.add_argument("--consultas", default="config/consultas.yaml")
    buscar.add_argument("--fontes-config", default="config/fontes.yaml")
    buscar.add_argument("--saida", default="dados/execucoes")
    buscar.add_argument("--limite", type=int, default=100)
    buscar.add_argument("--email-openalex", default=None)
    grupo = buscar.add_mutually_exclusive_group()
    grupo.add_argument(
        "--fontes",
        default=None,
        help="Lista separada por vírgulas. Exemplo: openalex,eric. Sobrescreve a seleção padrão.",
    )
    grupo.add_argument(
        "--todas-fontes-automaticas",
        action="store_true",
        help="Executa todas as fontes com conector automático habilitadas em fontes.yaml.",
    )

    for nome in ("importar-ris", "importar-csv"):
        comando = sub.add_parser(nome, help="Importa uma exportação bibliográfica.")
        comando.add_argument("--arquivo", required=True)
        comando.add_argument("--fonte", required=True)
        comando.add_argument("--saida", default="dados/importados")

    return parser


def main():
    parser = criar_parser()
    args = parser.parse_args()

    if args.comando == "validar":
        problemas = validar_configuracoes(args.consultas, args.fontes)
        if problemas:
            print("\n".join(f"- {item}" for item in problemas))
            raise SystemExit(1)
        print("Configurações válidas.")
        return

    if args.comando == "fontes":
        print(json.dumps(listar_fontes(args.config), ensure_ascii=False, indent=2))
        return

    if args.comando == "buscar":
        if args.limite <= 0:
            parser.error("--limite deve ser maior que zero.")
        selecionadas = None
        if args.fontes:
            selecionadas = [nome.strip() for nome in args.fontes.split(",") if nome.strip()]
        resumo = executar_buscas(
            args.consultas,
            args.fontes_config,
            args.saida,
            args.limite,
            args.email_openalex,
            selecionadas,
        )
        print(json.dumps(resumo, ensure_ascii=False, indent=2, default=str))
        return

    if args.comando in ("importar-ris", "importar-csv"):
        if args.comando == "importar-ris":
            registros = importar_ris(args.arquivo, args.fonte)
        else:
            registros = importar_csv(args.arquivo, args.fonte)
        resumo = salvar_execucao(
            Path(args.saida) / Path(args.arquivo).stem,
            registros,
            [],
            [],
        )
        print(json.dumps(resumo, ensure_ascii=False, indent=2, default=str))


if __name__ == "__main__":
    main()
