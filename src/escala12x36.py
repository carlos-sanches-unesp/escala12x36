"""Gera a escala anual de vigilância a partir de uma configuração TOML."""

import argparse
import csv
import re
import sys
import tomllib
from datetime import date, timedelta
from pathlib import Path
from tempfile import NamedTemporaryFile

OUTPUT = Path("results/escala.csv")
PAIRS = (("B", "A"), ("D", "C"))


def load_config(path: Path) -> tuple[date, int, int]:
    with path.open("rb") as file:
        config = tomllib.load(file)

    reference = config["data_referencia_inicial"]
    if not isinstance(reference, str) or not re.fullmatch(
        r"[0-9]{4}/[0-9]{2}/[0-9]{2}", reference
    ):
        raise ValueError("data_referencia_inicial deve usar o formato AAAA/MM/DD")
    try:
        origin = date.fromisoformat(reference.replace("/", "-"))
    except ValueError as error:
        raise ValueError("data_referencia_inicial deve ser uma data válida") from error

    cycle = config["dias_ciclo_inversao"]
    if type(cycle) is not int or cycle <= 0:
        raise ValueError("dias_ciclo_inversao deve ser um inteiro positivo")

    year = config["ano_geracao_escala"]
    if type(year) is not int or not 1 <= year <= 9998:
        raise ValueError("ano_geracao_escala deve ser um inteiro entre 1 e 9998")

    if config["arquivo_saida"] != OUTPUT.as_posix():
        raise ValueError(f"arquivo_saida deve ser {OUTPUT.as_posix()}")
    return origin, cycle, year


def write_schedule(origin: date, cycle: int, year: int) -> None:
    day = date(year, 1, 1)
    end = date(year + 1, 1, 1)
    output = Path(__file__).resolve().parent.parent / OUTPUT
    output.parent.mkdir(parents=True, exist_ok=True)

    with NamedTemporaryFile(
        mode="w", encoding="utf-8", newline="", dir=output.parent, delete=False
    ) as file:
        temporary = Path(file.name)
        try:
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(("data", "turno", "turma"))
            while day < end:
                offset = (day - origin).days
                teams = PAIRS[offset % 2]
                if (offset // cycle) % 2:
                    teams = teams[::-1]
                formatted_day = f"{day.day:02d}/{day.month:02d}/{day.year:04d}"
                writer.writerow((formatted_day, "diurno", teams[0]))
                writer.writerow((formatted_day, "noturno", teams[1]))
                day += timedelta(days=1)
            file.close()
            temporary.replace(output)
        finally:
            temporary.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    args = parser.parse_args()
    try:
        write_schedule(*load_config(args.config))
    except KeyError as error:
        print(f"Erro: chave obrigatória ausente: {error.args[0]}", file=sys.stderr)
        return 1
    except (OSError, ValueError) as error:
        print(f"Erro: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
