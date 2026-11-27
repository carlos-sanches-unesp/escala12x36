"""Interface de verificação do projeto."""

import argparse
import sys
import tomllib
from pathlib import Path


def check() -> int:
    root = Path(__file__).resolve().parent
    try:
        with (root / "pyproject.toml").open("rb") as config:
            project = tomllib.load(config)["project"]
        if project["name"] != "escala12x36":
            raise ValueError("o nome do projeto deve ser escala12x36")
        for field in ("version", "description", "readme", "requires-python"):
            if not isinstance(project[field], str) or not project[field].strip():
                raise ValueError(f"campo inválido em [project]: {field}")
        for path in (root / project["readme"], root / "AGENTS.md"):
            if not path.is_file():
                raise ValueError(f"documento ausente: {path.name}")
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Falha na verificação: {error}", file=sys.stderr)
        return 1

    print("Bootstrap verificado.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    check_command = commands.add_parser("check", help="verifica o bootstrap")
    check_command.set_defaults(run=check)
    args = parser.parse_args()
    return args.run()


if __name__ == "__main__":
    raise SystemExit(main())
