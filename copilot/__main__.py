"""Entry point: `python -m copilot`."""

from __future__ import annotations

import argparse
import sys

from . import __version__


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="copilot",
        description="Responde perguntas sobre a base de conhecimento, sempre com a fonte.",
    )
    parser.add_argument("--version", action="store_true", help="mostra a versão e sai")
    parser.add_argument("question", nargs="?", help="pergunta em linguagem natural")
    args = parser.parse_args(argv)

    if args.version:
        print(f"copilot-kb {__version__}")
        return 0

    if not args.question:
        parser.print_help()
        return 2

    print("Ainda não implementado: a recuperação com citação entra no card E1.1.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
